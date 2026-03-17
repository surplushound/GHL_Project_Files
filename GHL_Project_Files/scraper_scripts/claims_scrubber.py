#!/usr/bin/env python3
import argparse
import logging
import pandas as pd
import re
import shutil
import time
from pathlib import Path
from datetime import datetime

try:
    from docx import Document
except ImportError:
    Document = None

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger("claim_scrubber")


def ensure_dir(path: Path, retries: int = 3, delay: float = 0.25):
    """Robustly ensure directory exists even under VirtualBox shared-folder issues."""
    for attempt in range(retries):
        try:
            if not path.exists():
                path.mkdir(parents=True, exist_ok=True)
            if path.is_dir():
                return
        except FileExistsError:
            # rare: virtualbox race — sleep and retry
            time.sleep(delay)
        except Exception as e:
            logger.warning("Attempt %d failed to ensure %s: %s", attempt + 1, path, e)
            time.sleep(delay)
    if not path.exists():
        logger.error("❌ Failed to ensure directory: %s (after %d attempts)", path, retries)


def sanitize_filename(name: str) -> str:
    """Strip invalid path characters."""
    if not isinstance(name, str):
        name = str(name)
    safe = re.sub(r'[<>:"/\\|?*]', "_", name)
    return safe.strip()[:150]


def read_any_file(path: Path, sheet=None):
    """Read Excel/CSV safely."""
    if not path.exists():
        raise FileNotFoundError(f"Missing file: {path}")
    ext = path.suffix.lower()
    if ext in (".xlsx", ".xls"):
        excel = pd.ExcelFile(path)
        if sheet is None:
            sheet = excel.sheet_names[0]
            logger.info(f"No sheet specified; using first sheet: {sheet}")
        return pd.read_excel(excel, sheet_name=sheet)
    if ext == ".csv":
        return pd.read_csv(path)
    raise ValueError(f"Unsupported file type: {ext}")


def main():
    p = argparse.ArgumentParser(description="Filter >= min_amount and create per-claim folders.")
    p.add_argument("--claims", required=True)
    p.add_argument("--estates", required=True)
    p.add_argument("--out-root", required=True)
    p.add_argument("--min-amount", type=float, default=50000.0)
    p.add_argument("--make-docx", action="store_true")
    p.add_argument("--claims-sheet", default=None)
    p.add_argument("--estates-sheet", default=None)
    args = p.parse_args()

    claims_path = Path(args.claims)
    estates_path = Path(args.estates)
    out_root = Path(args.out_root)

    for f in (claims_path, estates_path):
        if not f.exists():
            logger.error("File not found: %s", f)
            raise SystemExit(2)

    if out_root.exists():
        logger.info("🧹 Clearing old results in %s ...", out_root)
        try:
            shutil.rmtree(out_root)
        except Exception as e:
            logger.error("Could not clear results dir: %s", e)
    ensure_dir(out_root)

    logger.info("Reading claims from: %s", claims_path)
    claims_df = read_any_file(claims_path, sheet=args.claims_sheet)
    logger.info("Reading estates from: %s", estates_path)
    estates_df = read_any_file(estates_path, sheet=args.estates_sheet)

    claims_df.columns = [c.strip().upper() for c in claims_df.columns]
    estates_df.columns = [c.strip().upper() for c in estates_df.columns]

    # Detect amount column
    amount_col = None
    for candidate in ["AMOUNT", "CLAIM_AMOUNT", "SURPLUS_AMOUNT"]:
        if candidate in claims_df.columns:
            amount_col = candidate
            break
    if not amount_col:
        amount_col = claims_df.columns[min(14, len(claims_df.columns) - 1)]

    claims_df[amount_col] = pd.to_numeric(claims_df[amount_col], errors="coerce").fillna(0)
    filtered_claims = claims_df[claims_df[amount_col] >= args.min_amount]
    logger.info("Filtered by amount >= %.0f : %d rows kept", args.min_amount, len(filtered_claims))

    estate_cols = [c for c in estates_df.columns if any(x in c for x in ["ESCHEAT", "DATE", "DECEASED"])]
    if estate_cols:
        before = len(estates_df)
        estates_df = estates_df[~estates_df[estate_cols].notna().any(axis=1)]
        logger.info("Estates rows after removing escheated dates: %d / %d", len(estates_df), before)
    else:
        logger.warning("No estate date columns found; skipping")

    if "OWNER_NAME" in filtered_claims.columns and "NAME" in estates_df.columns:
        filtered_claims = filtered_claims[~filtered_claims["OWNER_NAME"].isin(estates_df["NAME"])]
    logger.info("Final claims after exclusions: %d", len(filtered_claims))

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    summary_path = out_root / f"summary_filtered_claims_{timestamp}.csv"
    try:
        filtered_claims.to_csv(summary_path, index=False)
        logger.info("Wrote summary CSV: %s", summary_path)
    except Exception as e:
        logger.error("Failed to write summary CSV: %s", e)

    for _, row in filtered_claims.iterrows():
        prop_id = sanitize_filename(str(row.get("PROPERTY_ID", "UnknownID")))
        owner = sanitize_filename(str(row.get("OWNER_NAME", "UnknownOwner")))
        claim_dir = out_root / f"{prop_id} - {owner}"
        ensure_dir(claim_dir)

        try:
            ensure_dir(claim_dir)
            pd.DataFrame([row]).to_csv(claim_dir / "claim_row.csv", index=False)
        except Exception as e:
            logger.error("Failed to write claim_row.csv for %s: %s", owner, e)
            continue

        if args.make_docx and Document:
            try:
                ensure_dir(claim_dir)
                doc = Document()
                doc.add_heading("Claim Information", 0)
                for col, val in row.items():
                    doc.add_paragraph(f"{col}: {val}")
                doc.save(claim_dir / "claim_info.docx")
            except Exception as e:
                logger.error("Failed to write docx for %s: %s", owner, e)
                continue

    logger.info("✅ Processing complete at %s", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))


if __name__ == "__main__":
    main()