# Local n8n (Docker) - quick start

This compose file runs n8n locally and mounts `D:/share` into the container at `/data` so workflows can read/write files from your Windows drive.

Steps (run in PowerShell):

1. Ensure Docker Desktop is running and the `D:` drive is shared in Docker settings (Settings → Resources → File Sharing).

2. Start the stack:

```powershell
cd D:\share
docker compose up -d
```

If your Docker installation uses the legacy command, use `docker-compose up -d`.

3. View logs:

```powershell
docker logs -f n8n-local
```

4. Verify the mount from inside the container (optional):

```powershell
docker exec -it n8n-local sh
ls -la /data/Desktop/Antigravity
exit
```

5. In your n8n workflow, set file paths to the mounted location. Example for `Read/Write File` nodes:

`/data/Desktop/Antigravity/Brevard_With_Eval_Results.xlsx`

Notes:
- Replace `youruser` / `yourpass` in `docker-compose.yml` with secure credentials before first use.
- The `./n8n_data` folder (created beside this README) stores n8n config and credentials persistently.
- If you prefer Google Sheets instead of accessing local files from the workflow, I can update the workflow to use Google Drive / Sheets nodes.
