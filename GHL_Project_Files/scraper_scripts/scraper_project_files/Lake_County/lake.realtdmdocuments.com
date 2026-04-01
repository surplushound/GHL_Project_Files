{
  "log": {
    "version": "1.2",
    "creator": {
      "name": "WebInspector",
      "version": "537.36"
    },
    "pages": [
      {
        "startedDateTime": "2025-12-08T09:40:37.659Z",
        "id": "page_8",
        "title": "https://lake.realtdm.com/public/cases/details",
        "pageTimings": {
          "onContentLoad": 1705.9540000045672,
          "onLoad": 1746.5770000126213
        }
      }
    ],
    "entries": [
      {
        "_connectionId": "799443",
        "_initiator": {
          "type": "script",
          "stack": {
            "callFrames": [
              {
                "functionName": "send",
                "scriptId": "3041",
                "url": "https://lake.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 25631
              },
              {
                "functionName": "ajax",
                "scriptId": "3041",
                "url": "https://lake.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 21519
              },
              {
                "functionName": "m.fn.load",
                "scriptId": "3041",
                "url": "https://lake.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 28478
              },
              {
                "functionName": "toggleTabs",
                "scriptId": "3049",
                "url": "https://lake.realtdm.com/includes/javascript/public/public.js?v=1.0.68.001",
                "lineNumber": 86,
                "columnNumber": 10
              },
              {
                "functionName": "",
                "scriptId": "3049",
                "url": "https://lake.realtdm.com/includes/javascript/public/public.js?v=1.0.68.001",
                "lineNumber": 71,
                "columnNumber": 2
              },
              {
                "functionName": "dispatch",
                "scriptId": "3041",
                "url": "https://lake.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 2,
                "columnNumber": 8548
              },
              {
                "functionName": "r.handle",
                "scriptId": "3041",
                "url": "https://lake.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 2,
                "columnNumber": 5251
              }
            ]
          }
        },
        "_priority": "High",
        "_resourceType": "xhr",
        "cache": {},
        "connection": "443",
        "pageref": "page_8",
        "request": {
          "method": "POST",
          "url": "https://lake.realtdm.com/public/cases/dspCaseParties",
          "httpVersion": "http/2.0",
          "headers": [
            {
              "name": ":authority",
              "value": "lake.realtdm.com"
            },
            {
              "name": ":method",
              "value": "POST"
            },
            {
              "name": ":path",
              "value": "/public/cases/dspCaseParties"
            },
            {
              "name": ":scheme",
              "value": "https"
            },
            {
              "name": "accept",
              "value": "text/html, */*; q=0.01"
            },
            {
              "name": "accept-encoding",
              "value": "gzip, deflate, br, zstd"
            },
            {
              "name": "accept-language",
              "value": "en-US,en;q=0.9"
            },
            {
              "name": "cache-control",
              "value": "no-cache"
            },
            {
              "name": "content-length",
              "value": "31"
            },
            {
              "name": "content-type",
              "value": "application/x-www-form-urlencoded; charset=UTF-8"
            },
            {
              "name": "cookie",
              "value": "cfid=a77c14ea-b954-4cd6-8881-425355292cd0; cftoken=0; JSESSIONID=B8F11CC3E5902D2253590DF9A9680431; AWSALB=i8S6FN3qj0OFv3eYYNM6jqsEo6BlaoaId7N3otH/Up794LN08NzAkDpjODkghQorbRw5AHkuhCVHGGKd3wXbYDy40geJ2CJEfmoNVlBaU3qVM2mMOLT5BLlbosuG; AWSALBCORS=i8S6FN3qj0OFv3eYYNM6jqsEo6BlaoaId7N3otH/Up794LN08NzAkDpjODkghQorbRw5AHkuhCVHGGKd3wXbYDy40geJ2CJEfmoNVlBaU3qVM2mMOLT5BLlbosuG"
            },
            {
              "name": "dnt",
              "value": "1"
            },
            {
              "name": "origin",
              "value": "https://lake.realtdm.com"
            },
            {
              "name": "pragma",
              "value": "no-cache"
            },
            {
              "name": "priority",
              "value": "u=1, i"
            },
            {
              "name": "referer",
              "value": "https://lake.realtdm.com/public/cases/details"
            },
            {
              "name": "sec-ch-ua",
              "value": "\"Google Chrome\";v=\"143\", \"Chromium\";v=\"143\", \"Not A(Brand\";v=\"24\""
            },
            {
              "name": "sec-ch-ua-mobile",
              "value": "?0"
            },
            {
              "name": "sec-ch-ua-platform",
              "value": "\"Windows\""
            },
            {
              "name": "sec-fetch-dest",
              "value": "empty"
            },
            {
              "name": "sec-fetch-mode",
              "value": "cors"
            },
            {
              "name": "sec-fetch-site",
              "value": "same-origin"
            },
            {
              "name": "user-agent",
              "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
            },
            {
              "name": "x-requested-with",
              "value": "XMLHttpRequest"
            }
          ],
          "queryString": [],
          "cookies": [
            {
              "name": "cfid",
              "value": "a77c14ea-b954-4cd6-8881-425355292cd0",
              "path": "/",
              "domain": "lake.realtdm.com",
              "expires": "2027-01-12T09:39:57.326Z",
              "httpOnly": true,
              "secure": false
            },
            {
              "name": "cftoken",
              "value": "0",
              "path": "/",
              "domain": "lake.realtdm.com",
              "expires": "2027-01-12T09:39:57.326Z",
              "httpOnly": true,
              "secure": false
            },
            {
              "name": "JSESSIONID",
              "value": "B8F11CC3E5902D2253590DF9A9680431",
              "path": "/",
              "domain": "lake.realtdm.com",
              "expires": "1969-12-31T23:59:59.000Z",
              "httpOnly": true,
              "secure": true
            },
            {
              "name": "AWSALB",
              "value": "i8S6FN3qj0OFv3eYYNM6jqsEo6BlaoaId7N3otH/Up794LN08NzAkDpjODkghQorbRw5AHkuhCVHGGKd3wXbYDy40geJ2CJEfmoNVlBaU3qVM2mMOLT5BLlbosuG",
              "path": "/",
              "domain": "lake.realtdm.com",
              "expires": "2025-12-15T09:40:39.152Z",
              "httpOnly": false,
              "secure": false
            },
            {
              "name": "AWSALBCORS",
              "value": "i8S6FN3qj0OFv3eYYNM6jqsEo6BlaoaId7N3otH/Up794LN08NzAkDpjODkghQorbRw5AHkuhCVHGGKd3wXbYDy40geJ2CJEfmoNVlBaU3qVM2mMOLT5BLlbosuG",
              "path": "/",
              "domain": "lake.realtdm.com",
              "expires": "2025-12-15T09:40:39.152Z",
              "httpOnly": false,
              "secure": true,
              "sameSite": "None"
            }
          ],
          "headersSize": -1,
          "bodySize": 31,
          "postData": {
            "mimeType": "application/x-www-form-urlencoded; charset=UTF-8",
            "text": "caseID=83739&pageNum=1&control=",
            "params": [
              {
                "name": "caseID",
                "value": "83739"
              },
              {
                "name": "pageNum",
                "value": "1"
              },
              {
                "name": "control",
                "value": ""
              }
            ]
          }
        },
        "response": {
          "status": 200,
          "statusText": "",
          "httpVersion": "http/2.0",
          "headers": [
            {
              "name": "content-length",
              "value": "4310"
            },
            {
              "name": "content-type",
              "value": "text/html;charset=UTF-8"
            },
            {
              "name": "date",
              "value": "Mon, 08 Dec 2025 09:40:47 GMT"
            },
            {
              "name": "server",
              "value": "Apache-Coyote/1.1"
            }
          ],
          "cookies": [],
          "content": {
            "size": 4310,
            "mimeType": "text/html",
            "text": "<div class=\"public-titles\">\n<div class=\"public-pagination\">\n<span class=\"muted text-small\">Found 14 records on 2 pages</span>\n<div class=\"btn-group\">\n<a href=\"javascript:void(0)\" class=\"btn dropdown-toggle\" data-toggle=\"dropdown\">\nPage 1 of 2\n<span class=\"caret\"></span>\n</a>\n<ul class=\"dropdown-menu text-left\">\n<li><a href=\"javascript:void(0)\" class=\"public-pagination-page\" data-pagenumber=\"1\"><strong>Page 1</strong> of 2</a></li>\n<li><a href=\"javascript:void(0)\" class=\"public-pagination-page\" data-pagenumber=\"2\"><strong>Page 2</strong> of 2</a></li>\n</ul>\n</div>\n</div>\n<h1>Case Parties</h1>\n</div>\n<table class=\"table table-public\">\n<thead>\n<th width=\"250\">Name</th>\n<th width=\"150\">Party Type</th>\n<th>Street Address</th>\n<th>City</th>\n<th>State</th>\n<th>Zip</th>\n<th>Country</th>\n</thead>\n<tr>\n<td>\nKEYS FUNDING LLC - 6023\n</td>\n<td class=\"text-small\">APPLICANT</td>\n<td class=\"text-small\">PO BOX 71540 </td>\n<td class=\"text-small\">PHILADELPHIA</td>\n<td class=\"text-small\">PA</td>\n<td class=\"text-small\">19176-1540</td>\n<td class=\"text-small\">United States</td>\n</tr>\n<tr>\n<td>\n<span data-toggle=\"tooltip\" data-placement=\"right\" title=\"PATRICK L STTRICKLAND, REGISTERED AGENT O/B/O WUNDERTWINS, LLC\">\nPATRICK L STTRICKLAND, REGISTE...\n<div class=\"muted text-tiny\">hover to see full name</div>\n</span>\n</td>\n<td class=\"text-small\">OWNER</td>\n<td class=\"text-small\">6435 BRIDGECREST DRIVE </td>\n<td class=\"text-small\">LITHIA</td>\n<td class=\"text-small\">FL</td>\n<td class=\"text-small\">33547</td>\n<td class=\"text-small\">United States</td>\n</tr>\n<tr>\n<td>\nWUNDERTWINS, LLC\n</td>\n<td class=\"text-small\">OWNER</td>\n<td class=\"text-small\">1942 RIVEREDGE DRIVE </td>\n<td class=\"text-small\">TARPON SPRINGS</td>\n<td class=\"text-small\">FL</td>\n<td class=\"text-small\">34689</td>\n<td class=\"text-small\">United States</td>\n</tr>\n<tr>\n<td>\nWUNDERTWINS LLC\n</td>\n<td class=\"text-small\">OWNER</td>\n<td class=\"text-small\">1942 RIVEREDGE DR </td>\n<td class=\"text-small\">TARPON SPRINGS</td>\n<td class=\"text-small\">FL</td>\n<td class=\"text-small\">34689</td>\n<td class=\"text-small\">United States</td>\n</tr>\n<tr>\n<td>\nWUNDERTWINS LLC\n</td>\n<td class=\"text-small\">PROPERTY</td>\n<td class=\"text-small\">509 N 13TH ST PLEASE POST PROPERTY</td>\n<td class=\"text-small\">LEESBURG</td>\n<td class=\"text-small\">FL</td>\n<td class=\"text-small\">34748</td>\n<td class=\"text-small\">United States</td>\n</tr>\n<tr>\n<td>\n<span data-toggle=\"tooltip\" data-placement=\"right\" title=\"CITY OF LEESBURG POLICE DEPARTMENT ATTN: ADMINISTRATIVE ASSISTANT CODE ENFORCEMENT SECTION\">\nCITY OF LEESBURG POLICE DEPART...\n<div class=\"muted text-tiny\">hover to see full name</div>\n</span>\n</td>\n<td class=\"text-small\">INTERESTED PARTY</td>\n<td class=\"text-small\">115 EAST MAGNOLIA STREET </td>\n<td class=\"text-small\">LEESBURG</td>\n<td class=\"text-small\">FL</td>\n<td class=\"text-small\">34748</td>\n<td class=\"text-small\">United States</td>\n</tr>\n<tr>\n<td>\nFONG HOLDINGS, LLC\n</td>\n<td class=\"text-small\">INTERESTED PARTY</td>\n<td class=\"text-small\">12206 SW 1ST STREET </td>\n<td class=\"text-small\">MICANOPY</td>\n<td class=\"text-small\">FL</td>\n<td class=\"text-small\">32667</td>\n<td class=\"text-small\">United States</td>\n</tr>\n<tr>\n<td>\nFONG HOLDINGS, LLC\n</td>\n<td class=\"text-small\">INTERESTED PARTY</td>\n<td class=\"text-small\">PO BOX 836 </td>\n<td class=\"text-small\">MICANOPY</td>\n<td class=\"text-small\">FL</td>\n<td class=\"text-small\">32667</td>\n<td class=\"text-small\">United States</td>\n</tr>\n<tr>\n<td>\n<span data-toggle=\"tooltip\" data-placement=\"right\" title=\"THE CITY OF LEESBURG, FLORIDA FRED A MORRISON MCLIN BURNSED, PA\">\nTHE CITY OF LEESBURG, FLORIDA ...\n<div class=\"muted text-tiny\">hover to see full name</div>\n</span>\n</td>\n<td class=\"text-small\">INTERESTED PARTY</td>\n<td class=\"text-small\">PO BOX 491357 </td>\n<td class=\"text-small\">LEESBURG</td>\n<td class=\"text-small\">FL</td>\n<td class=\"text-small\">34749-1357</td>\n<td class=\"text-small\">United States</td>\n</tr>\n<tr>\n<td>\nEDIBERTO LLERA\n</td>\n<td class=\"text-small\">INTERESTED PARTY</td>\n<td class=\"text-small\">515 DIVISION ST </td>\n<td class=\"text-small\">TARPON SPRINGS</td>\n<td class=\"text-small\">FL</td>\n<td class=\"text-small\">34689</td>\n<td class=\"text-small\">United States</td>\n</tr>\n</table>\n<script type=\"text/javascript\">\n$(function () {\n$(\"[data-toggle='tooltip']\").tooltip();\n});\n</script>"
          },
          "redirectURL": "",
          "headersSize": -1,
          "bodySize": -1,
          "_transferSize": 4407,
          "_error": null,
          "_fetchedViaServiceWorker": false
        },
        "serverIPAddress": "54.173.58.195",
        "startedDateTime": "2025-12-08T09:40:47.241Z",
        "time": 233.63800000515766,
        "timings": {
          "blocked": 1.3740000195298343,
          "dns": -1,
          "ssl": -1,
          "connect": -1,
          "send": 0.42499999999999993,
          "wait": 230.91499999296292,
          "receive": 0.9239999926649034,
          "_blocked_queueing": 0.5950000195298344,
          "_workerStart": -1,
          "_workerReady": -1,
          "_workerFetchStart": -1,
          "_workerRespondWithSettled": -1
        }
      },
      {
        "_connectionId": "799443",
        "_initiator": {
          "type": "script",
          "stack": {
            "callFrames": [
              {
                "functionName": "send",
                "scriptId": "3041",
                "url": "https://lake.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 25631
              },
              {
                "functionName": "ajax",
                "scriptId": "3041",
                "url": "https://lake.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 21519
              },
              {
                "functionName": "m.fn.load",
                "scriptId": "3041",
                "url": "https://lake.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 28478
              },
              {
                "functionName": "toggleTabs",
                "scriptId": "3049",
                "url": "https://lake.realtdm.com/includes/javascript/public/public.js?v=1.0.68.001",
                "lineNumber": 86,
                "columnNumber": 10
              },
              {
                "functionName": "",
                "scriptId": "3049",
                "url": "https://lake.realtdm.com/includes/javascript/public/public.js?v=1.0.68.001",
                "lineNumber": 71,
                "columnNumber": 2
              },
              {
                "functionName": "dispatch",
                "scriptId": "3041",
                "url": "https://lake.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 2,
                "columnNumber": 8548
              },
              {
                "functionName": "r.handle",
                "scriptId": "3041",
                "url": "https://lake.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 2,
                "columnNumber": 5251
              }
            ]
          }
        },
        "_priority": "High",
        "_resourceType": "xhr",
        "cache": {},
        "connection": "443",
        "pageref": "page_8",
        "request": {
          "method": "POST",
          "url": "https://lake.realtdm.com/public/cases/dspCaseSummary",
          "httpVersion": "http/2.0",
          "headers": [
            {
              "name": ":authority",
              "value": "lake.realtdm.com"
            },
            {
              "name": ":method",
              "value": "POST"
            },
            {
              "name": ":path",
              "value": "/public/cases/dspCaseSummary"
            },
            {
              "name": ":scheme",
              "value": "https"
            },
            {
              "name": "accept",
              "value": "text/html, */*; q=0.01"
            },
            {
              "name": "accept-encoding",
              "value": "gzip, deflate, br, zstd"
            },
            {
              "name": "accept-language",
              "value": "en-US,en;q=0.9"
            },
            {
              "name": "cache-control",
              "value": "no-cache"
            },
            {
              "name": "content-length",
              "value": "31"
            },
            {
              "name": "content-type",
              "value": "application/x-www-form-urlencoded; charset=UTF-8"
            },
            {
              "name": "cookie",
              "value": "cfid=a77c14ea-b954-4cd6-8881-425355292cd0; cftoken=0; JSESSIONID=B8F11CC3E5902D2253590DF9A9680431; AWSALB=i8S6FN3qj0OFv3eYYNM6jqsEo6BlaoaId7N3otH/Up794LN08NzAkDpjODkghQorbRw5AHkuhCVHGGKd3wXbYDy40geJ2CJEfmoNVlBaU3qVM2mMOLT5BLlbosuG; AWSALBCORS=i8S6FN3qj0OFv3eYYNM6jqsEo6BlaoaId7N3otH/Up794LN08NzAkDpjODkghQorbRw5AHkuhCVHGGKd3wXbYDy40geJ2CJEfmoNVlBaU3qVM2mMOLT5BLlbosuG"
            },
            {
              "name": "dnt",
              "value": "1"
            },
            {
              "name": "origin",
              "value": "https://lake.realtdm.com"
            },
            {
              "name": "pragma",
              "value": "no-cache"
            },
            {
              "name": "priority",
              "value": "u=1, i"
            },
            {
              "name": "referer",
              "value": "https://lake.realtdm.com/public/cases/details"
            },
            {
              "name": "sec-ch-ua",
              "value": "\"Google Chrome\";v=\"143\", \"Chromium\";v=\"143\", \"Not A(Brand\";v=\"24\""
            },
            {
              "name": "sec-ch-ua-mobile",
              "value": "?0"
            },
            {
              "name": "sec-ch-ua-platform",
              "value": "\"Windows\""
            },
            {
              "name": "sec-fetch-dest",
              "value": "empty"
            },
            {
              "name": "sec-fetch-mode",
              "value": "cors"
            },
            {
              "name": "sec-fetch-site",
              "value": "same-origin"
            },
            {
              "name": "user-agent",
              "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
            },
            {
              "name": "x-requested-with",
              "value": "XMLHttpRequest"
            }
          ],
          "queryString": [],
          "cookies": [
            {
              "name": "cfid",
              "value": "a77c14ea-b954-4cd6-8881-425355292cd0",
              "path": "/",
              "domain": "lake.realtdm.com",
              "expires": "2027-01-12T09:39:57.326Z",
              "httpOnly": true,
              "secure": false
            },
            {
              "name": "cftoken",
              "value": "0",
              "path": "/",
              "domain": "lake.realtdm.com",
              "expires": "2027-01-12T09:39:57.326Z",
              "httpOnly": true,
              "secure": false
            },
            {
              "name": "JSESSIONID",
              "value": "B8F11CC3E5902D2253590DF9A9680431",
              "path": "/",
              "domain": "lake.realtdm.com",
              "expires": "1969-12-31T23:59:59.000Z",
              "httpOnly": true,
              "secure": true
            },
            {
              "name": "AWSALB",
              "value": "i8S6FN3qj0OFv3eYYNM6jqsEo6BlaoaId7N3otH/Up794LN08NzAkDpjODkghQorbRw5AHkuhCVHGGKd3wXbYDy40geJ2CJEfmoNVlBaU3qVM2mMOLT5BLlbosuG",
              "path": "/",
              "domain": "lake.realtdm.com",
              "expires": "2025-12-15T09:40:39.152Z",
              "httpOnly": false,
              "secure": false
            },
            {
              "name": "AWSALBCORS",
              "value": "i8S6FN3qj0OFv3eYYNM6jqsEo6BlaoaId7N3otH/Up794LN08NzAkDpjODkghQorbRw5AHkuhCVHGGKd3wXbYDy40geJ2CJEfmoNVlBaU3qVM2mMOLT5BLlbosuG",
              "path": "/",
              "domain": "lake.realtdm.com",
              "expires": "2025-12-15T09:40:39.152Z",
              "httpOnly": false,
              "secure": true,
              "sameSite": "None"
            }
          ],
          "headersSize": -1,
          "bodySize": 31,
          "postData": {
            "mimeType": "application/x-www-form-urlencoded; charset=UTF-8",
            "text": "caseID=83739&pageNum=1&control=",
            "params": [
              {
                "name": "caseID",
                "value": "83739"
              },
              {
                "name": "pageNum",
                "value": "1"
              },
              {
                "name": "control",
                "value": ""
              }
            ]
          }
        },
        "response": {
          "status": 200,
          "statusText": "",
          "httpVersion": "http/2.0",
          "headers": [
            {
              "name": "content-length",
              "value": "1168"
            },
            {
              "name": "content-type",
              "value": "text/html;charset=UTF-8"
            },
            {
              "name": "date",
              "value": "Mon, 08 Dec 2025 09:40:53 GMT"
            },
            {
              "name": "server",
              "value": "Apache-Coyote/1.1"
            }
          ],
          "cookies": [],
          "content": {
            "size": 1168,
            "mimeType": "text/html",
            "text": "<div class=\"\" id=\"caseSummary\">\n<div class=\"public-titles\"><h1>Case Summary</h1></div>\n<div class=\"toggle-container\" id=\"summarySummary\">\n<table class=\"table no-borders toggle-container-content\">\n<tr>\n<td width=\"150\" class=\"text-right\"><strong>App Receive Date</strong></td>\n<td>August 22, 2025</td>\n</tr>\n<tr>\n<td class=\"text-right\"><strong>Sale Date</strong></td>\n<td>\nDecember 2, 2025\n</td>\n</tr>\n<tr>\n<td width=\"100\" class=\"text-right\"><strong>Publish Date(s)</strong></td>\n<td>\n1 - October 16, 2025<br/>\n2 - October 23, 2025<br/>\n3 - October 30, 2025<br/>\n4 - November 6, 2025\n</td>\n</tr>\n<tr>\n<td class=\"text-right\"><strong>Property Address</strong></td>\n<td>\n509 N 13TH ST<br />\nLEESBURG, FL 34748\n</td>\n</tr>\n<tr>\n<td width=\"100\" class=\"text-right\"><strong>Homestead</strong></td>\n<td>\nNo\n</td>\n</tr>\n<tr>\n<td width=\"100\" class=\"text-right\"><strong>Legal Description</strong></td>\n<td>\nLEESBURG, EDMUNDS ADD BEG AT NE COR OF SAID LOT 3, RUN S 117 FT, W 211.5 FT, N 117 FT TO N LINE OF SAID LOT 4, E ALONG N LINE OF SAID LOTS 3 & 4 A DIST OF 211.50 FT TO POB--LESS SUNSHINE AVE & LESS 7 FT POLE R/W--PB 1 PG 38 ORB 6007 PG 513\n</td>\n</tr>\n</table>\n</div>\n</div>"
          },
          "redirectURL": "",
          "headersSize": -1,
          "bodySize": -1,
          "_transferSize": 1265,
          "_error": null,
          "_fetchedViaServiceWorker": false
        },
        "serverIPAddress": "54.173.58.195",
        "startedDateTime": "2025-12-08T09:40:53.400Z",
        "time": 184.22299998928793,
        "timings": {
          "blocked": 1.3889999993946405,
          "dns": -1,
          "ssl": -1,
          "connect": -1,
          "send": 0.475,
          "wait": 181.3509999978952,
          "receive": 1.0079999919980764,
          "_blocked_queueing": 0.5999999993946403,
          "_workerStart": -1,
          "_workerReady": -1,
          "_workerFetchStart": -1,
          "_workerRespondWithSettled": -1
        }
      },
      {
        "_connectionId": "799443",
        "_initiator": {
          "type": "script",
          "stack": {
            "callFrames": [
              {
                "functionName": "send",
                "scriptId": "3041",
                "url": "https://lake.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 25631
              },
              {
                "functionName": "ajax",
                "scriptId": "3041",
                "url": "https://lake.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 21519
              },
              {
                "functionName": "m.fn.load",
                "scriptId": "3041",
                "url": "https://lake.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 28478
              },
              {
                "functionName": "toggleTabs",
                "scriptId": "3049",
                "url": "https://lake.realtdm.com/includes/javascript/public/public.js?v=1.0.68.001",
                "lineNumber": 86,
                "columnNumber": 10
              },
              {
                "functionName": "",
                "scriptId": "3049",
                "url": "https://lake.realtdm.com/includes/javascript/public/public.js?v=1.0.68.001",
                "lineNumber": 71,
                "columnNumber": 2
              },
              {
                "functionName": "dispatch",
                "scriptId": "3041",
                "url": "https://lake.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 2,
                "columnNumber": 8548
              },
              {
                "functionName": "r.handle",
                "scriptId": "3041",
                "url": "https://lake.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 2,
                "columnNumber": 5251
              }
            ]
          }
        },
        "_priority": "High",
        "_resourceType": "xhr",
        "cache": {},
        "connection": "443",
        "pageref": "page_8",
        "request": {
          "method": "POST",
          "url": "https://lake.realtdm.com/public/cases/dspCaseDocuments",
          "httpVersion": "http/2.0",
          "headers": [
            {
              "name": ":authority",
              "value": "lake.realtdm.com"
            },
            {
              "name": ":method",
              "value": "POST"
            },
            {
              "name": ":path",
              "value": "/public/cases/dspCaseDocuments"
            },
            {
              "name": ":scheme",
              "value": "https"
            },
            {
              "name": "accept",
              "value": "text/html, */*; q=0.01"
            },
            {
              "name": "accept-encoding",
              "value": "gzip, deflate, br, zstd"
            },
            {
              "name": "accept-language",
              "value": "en-US,en;q=0.9"
            },
            {
              "name": "cache-control",
              "value": "no-cache"
            },
            {
              "name": "content-length",
              "value": "31"
            },
            {
              "name": "content-type",
              "value": "application/x-www-form-urlencoded; charset=UTF-8"
            },
            {
              "name": "cookie",
              "value": "cfid=a77c14ea-b954-4cd6-8881-425355292cd0; cftoken=0; JSESSIONID=B8F11CC3E5902D2253590DF9A9680431; AWSALB=i8S6FN3qj0OFv3eYYNM6jqsEo6BlaoaId7N3otH/Up794LN08NzAkDpjODkghQorbRw5AHkuhCVHGGKd3wXbYDy40geJ2CJEfmoNVlBaU3qVM2mMOLT5BLlbosuG; AWSALBCORS=i8S6FN3qj0OFv3eYYNM6jqsEo6BlaoaId7N3otH/Up794LN08NzAkDpjODkghQorbRw5AHkuhCVHGGKd3wXbYDy40geJ2CJEfmoNVlBaU3qVM2mMOLT5BLlbosuG"
            },
            {
              "name": "dnt",
              "value": "1"
            },
            {
              "name": "origin",
              "value": "https://lake.realtdm.com"
            },
            {
              "name": "pragma",
              "value": "no-cache"
            },
            {
              "name": "priority",
              "value": "u=1, i"
            },
            {
              "name": "referer",
              "value": "https://lake.realtdm.com/public/cases/details"
            },
            {
              "name": "sec-ch-ua",
              "value": "\"Google Chrome\";v=\"143\", \"Chromium\";v=\"143\", \"Not A(Brand\";v=\"24\""
            },
            {
              "name": "sec-ch-ua-mobile",
              "value": "?0"
            },
            {
              "name": "sec-ch-ua-platform",
              "value": "\"Windows\""
            },
            {
              "name": "sec-fetch-dest",
              "value": "empty"
            },
            {
              "name": "sec-fetch-mode",
              "value": "cors"
            },
            {
              "name": "sec-fetch-site",
              "value": "same-origin"
            },
            {
              "name": "user-agent",
              "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
            },
            {
              "name": "x-requested-with",
              "value": "XMLHttpRequest"
            }
          ],
          "queryString": [],
          "cookies": [
            {
              "name": "cfid",
              "value": "a77c14ea-b954-4cd6-8881-425355292cd0",
              "path": "/",
              "domain": "lake.realtdm.com",
              "expires": "2027-01-12T09:39:57.326Z",
              "httpOnly": true,
              "secure": false
            },
            {
              "name": "cftoken",
              "value": "0",
              "path": "/",
              "domain": "lake.realtdm.com",
              "expires": "2027-01-12T09:39:57.326Z",
              "httpOnly": true,
              "secure": false
            },
            {
              "name": "JSESSIONID",
              "value": "B8F11CC3E5902D2253590DF9A9680431",
              "path": "/",
              "domain": "lake.realtdm.com",
              "expires": "1969-12-31T23:59:59.000Z",
              "httpOnly": true,
              "secure": true
            },
            {
              "name": "AWSALB",
              "value": "i8S6FN3qj0OFv3eYYNM6jqsEo6BlaoaId7N3otH/Up794LN08NzAkDpjODkghQorbRw5AHkuhCVHGGKd3wXbYDy40geJ2CJEfmoNVlBaU3qVM2mMOLT5BLlbosuG",
              "path": "/",
              "domain": "lake.realtdm.com",
              "expires": "2025-12-15T09:40:39.152Z",
              "httpOnly": false,
              "secure": false
            },
            {
              "name": "AWSALBCORS",
              "value": "i8S6FN3qj0OFv3eYYNM6jqsEo6BlaoaId7N3otH/Up794LN08NzAkDpjODkghQorbRw5AHkuhCVHGGKd3wXbYDy40geJ2CJEfmoNVlBaU3qVM2mMOLT5BLlbosuG",
              "path": "/",
              "domain": "lake.realtdm.com",
              "expires": "2025-12-15T09:40:39.152Z",
              "httpOnly": false,
              "secure": true,
              "sameSite": "None"
            }
          ],
          "headersSize": -1,
          "bodySize": 31,
          "postData": {
            "mimeType": "application/x-www-form-urlencoded; charset=UTF-8",
            "text": "caseID=83739&pageNum=1&control=",
            "params": [
              {
                "name": "caseID",
                "value": "83739"
              },
              {
                "name": "pageNum",
                "value": "1"
              },
              {
                "name": "control",
                "value": ""
              }
            ]
          }
        },
        "response": {
          "status": 200,
          "statusText": "",
          "httpVersion": "http/2.0",
          "headers": [
            {
              "name": "content-length",
              "value": "8954"
            },
            {
              "name": "content-type",
              "value": "text/html;charset=UTF-8"
            },
            {
              "name": "date",
              "value": "Mon, 08 Dec 2025 09:41:00 GMT"
            },
            {
              "name": "server",
              "value": "Apache-Coyote/1.1"
            }
          ],
          "cookies": [],
          "content": {
            "size": 8954,
            "mimeType": "text/html",
            "text": "<div class=\"public-titles\">\n<div class=\"public-pagination\">\n<span class=\"muted text-small\">Found 49 records on 3 pages</span>\n<div class=\"btn-group\">\n<a href=\"javascript:void(0)\" class=\"btn dropdown-toggle\" data-toggle=\"dropdown\">\nPage 1 of 3\n<span class=\"caret\"></span>\n</a>\n<ul class=\"dropdown-menu text-left\">\n<li><a href=\"javascript:void(0)\" class=\"public-pagination-page\" data-pagenumber=\"1\"><strong>Page 1</strong> of 3</a></li>\n<li><a href=\"javascript:void(0)\" class=\"public-pagination-page\" data-pagenumber=\"2\"><strong>Page 2</strong> of 3</a></li>\n<li><a href=\"javascript:void(0)\" class=\"public-pagination-page\" data-pagenumber=\"3\"><strong>Page 3</strong> of 3</a></li>\n</ul>\n</div>\n</div>\n<h1>Case Documents</h1>\n</div>\n<table class=\"table table-public\">\n<thead>\n<th width=\"10\"></th>\n<th>Document</th>\n<th width=\"300\">Details</th>\n<th width=\"100\" class=\"text-right\">Upload Date</th>\n<th width=\"50\" class=\"text-center\">View</th>\n</thead>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>Receipts</strong>\n<div class=\"text-small muted\">854-2023 Acclaim Receipt0003.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">December 5, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10179956\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>Tax Deed</strong>\n<div class=\"text-small muted\">854-2023 Recorded Tax Deed0001.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">December 5, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10179954\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>Clerks Affidavit Certificate of Mailing</strong>\n<div class=\"text-small muted\">854-2023 Recorded Affidavit0001.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">December 5, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10179953\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>Notice of Publication</strong>\n<div class=\"text-small muted\">854-2023 Recorded Notice0001.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">December 5, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10179952\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>Receipts</strong>\n<div class=\"text-small muted\">12-02-2025 Auction Deposits.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">December 4, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10177725\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>SURPLUS_LETTER</strong>\n<div class=\"text-small muted\">SURPLUS_LETTER.pdf</div>\n</td>\n<td>The Surplus Letter is now available</td>\n<td class=\"text-right\" width=\"150\">December 3, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10175320\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>SURPLUS_LETTER_LABELS</strong>\n<div class=\"text-small muted\">SURPLUS_LETTER_LABELS.pdf</div>\n</td>\n<td>Surplus Letter Labels Available</td>\n<td class=\"text-right\" width=\"150\">December 3, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10175319\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>Pacer Search</strong>\n<div class=\"text-small muted\">854-2023 Reschedule Pacer Search.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">December 2, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10165180\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>Receipts</strong>\n<div class=\"text-small muted\">854-2023 Reschedule.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">November 24, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10137092\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>Tax Collector Certification</strong>\n<div class=\"text-small muted\">854-2023 TC Final DR513 Rescheduled.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">November 21, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10136229\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>NOA_PUBLISHER</strong>\n<div class=\"text-small muted\">NOA_PUBLISHER0002.pdf</div>\n</td>\n<td>The NOA Publisher letter is available</td>\n<td class=\"text-right\" width=\"150\">November 21, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10135720\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>NOA_PUBLISHER_LABELS</strong>\n<div class=\"text-small muted\">NOA_PUBLISHER_LABELS.pdf</div>\n</td>\n<td>NOA Publishers Labels Available</td>\n<td class=\"text-right\" width=\"150\">November 21, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10135719\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>11-18-2025 Auction Deposits</strong>\n<div class=\"text-small muted\">11-18-2025 Auction Deposits.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">November 20, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10132409\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>NOA_PUBLISHER</strong>\n<div class=\"text-small muted\">NOA_PUBLISHER0001.pdf</div>\n</td>\n<td>The NOA Publisher letter is available</td>\n<td class=\"text-right\" width=\"150\">November 20, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10127342\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>NOA_PUBLISHER_LABELS</strong>\n<div class=\"text-small muted\">NOA_PUBLISHER_LABELS.pdf</div>\n</td>\n<td>NOA Publishers Labels Available</td>\n<td class=\"text-right\" width=\"150\">November 20, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10127341\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>BARRED_BIDDER</strong>\n<div class=\"text-small muted\">BARRED_BIDDER.pdf</div>\n</td>\n<td>The Barred Bidder is available</td>\n<td class=\"text-right\" width=\"150\">November 19, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10126924\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>854-2023 Fong Holdings LLC Returned Mail Certified.pdf</strong>\n<div class=\"text-small muted\">854-2023 Fong Holdings LLC Returned Mail Certified.pdf</div>\n</td>\n<td>A NOA Parties letter has been returned</td>\n<td class=\"text-right\" width=\"150\">November 19, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10124196\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>Pacer Search</strong>\n<div class=\"text-small muted\">854-2023 Pacer Search.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">November 18, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10116273\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>854-2023 Wundertwins LLC Sheriff Returns (2)0001.pdf</strong>\n<div class=\"text-small muted\">854-2023 Wundertwins LLC Sheriff Returns (2)0001.pdf</div>\n</td>\n<td>A Sheriff Letter was returned</td>\n<td class=\"text-right\" width=\"150\">November 7, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10074989\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>854-2023 Wundertwins LLC Sheriff Returns (2).pdf</strong>\n<div class=\"text-small muted\">854-2023 Wundertwins LLC Sheriff Returns (2).pdf</div>\n</td>\n<td>A Sheriff Letter was returned</td>\n<td class=\"text-right\" width=\"150\">November 7, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10074988\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n</table>\n"
          },
          "redirectURL": "",
          "headersSize": -1,
          "bodySize": -1,
          "_transferSize": 9060,
          "_error": null,
          "_fetchedViaServiceWorker": false
        },
        "serverIPAddress": "54.173.58.195",
        "startedDateTime": "2025-12-08T09:41:00.348Z",
        "time": 142.02800000202842,
        "timings": {
          "blocked": 1.8249999779053032,
          "dns": -1,
          "ssl": -1,
          "connect": -1,
          "send": 0.556,
          "wait": 139.2280000059679,
          "receive": 0.41900001815520227,
          "_blocked_queueing": 0.6009999779053032,
          "_workerStart": -1,
          "_workerReady": -1,
          "_workerFetchStart": -1,
          "_workerRespondWithSettled": -1
        }
      },
      {
        "_connectionId": "799443",
        "_initiator": {
          "type": "script",
          "stack": {
            "callFrames": [
              {
                "functionName": "send",
                "scriptId": "3041",
                "url": "https://lake.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 25631
              },
              {
                "functionName": "ajax",
                "scriptId": "3041",
                "url": "https://lake.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 21519
              },
              {
                "functionName": "m.fn.load",
                "scriptId": "3041",
                "url": "https://lake.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 28478
              },
              {
                "functionName": "toggleTabs",
                "scriptId": "3049",
                "url": "https://lake.realtdm.com/includes/javascript/public/public.js?v=1.0.68.001",
                "lineNumber": 86,
                "columnNumber": 10
              },
              {
                "functionName": "",
                "scriptId": "3049",
                "url": "https://lake.realtdm.com/includes/javascript/public/public.js?v=1.0.68.001",
                "lineNumber": 71,
                "columnNumber": 2
              },
              {
                "functionName": "dispatch",
                "scriptId": "3041",
                "url": "https://lake.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 2,
                "columnNumber": 8548
              },
              {
                "functionName": "r.handle",
                "scriptId": "3041",
                "url": "https://lake.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 2,
                "columnNumber": 5251
              }
            ]
          }
        },
        "_priority": "High",
        "_resourceType": "xhr",
        "cache": {},
        "connection": "443",
        "pageref": "page_8",
        "request": {
          "method": "POST",
          "url": "https://lake.realtdm.com/public/cases/dspDisbursements",
          "httpVersion": "http/2.0",
          "headers": [
            {
              "name": ":authority",
              "value": "lake.realtdm.com"
            },
            {
              "name": ":method",
              "value": "POST"
            },
            {
              "name": ":path",
              "value": "/public/cases/dspDisbursements"
            },
            {
              "name": ":scheme",
              "value": "https"
            },
            {
              "name": "accept",
              "value": "text/html, */*; q=0.01"
            },
            {
              "name": "accept-encoding",
              "value": "gzip, deflate, br, zstd"
            },
            {
              "name": "accept-language",
              "value": "en-US,en;q=0.9"
            },
            {
              "name": "cache-control",
              "value": "no-cache"
            },
            {
              "name": "content-length",
              "value": "31"
            },
            {
              "name": "content-type",
              "value": "application/x-www-form-urlencoded; charset=UTF-8"
            },
            {
              "name": "cookie",
              "value": "cfid=a77c14ea-b954-4cd6-8881-425355292cd0; cftoken=0; JSESSIONID=B8F11CC3E5902D2253590DF9A9680431; AWSALB=i8S6FN3qj0OFv3eYYNM6jqsEo6BlaoaId7N3otH/Up794LN08NzAkDpjODkghQorbRw5AHkuhCVHGGKd3wXbYDy40geJ2CJEfmoNVlBaU3qVM2mMOLT5BLlbosuG; AWSALBCORS=i8S6FN3qj0OFv3eYYNM6jqsEo6BlaoaId7N3otH/Up794LN08NzAkDpjODkghQorbRw5AHkuhCVHGGKd3wXbYDy40geJ2CJEfmoNVlBaU3qVM2mMOLT5BLlbosuG"
            },
            {
              "name": "dnt",
              "value": "1"
            },
            {
              "name": "origin",
              "value": "https://lake.realtdm.com"
            },
            {
              "name": "pragma",
              "value": "no-cache"
            },
            {
              "name": "priority",
              "value": "u=1, i"
            },
            {
              "name": "referer",
              "value": "https://lake.realtdm.com/public/cases/details"
            },
            {
              "name": "sec-ch-ua",
              "value": "\"Google Chrome\";v=\"143\", \"Chromium\";v=\"143\", \"Not A(Brand\";v=\"24\""
            },
            {
              "name": "sec-ch-ua-mobile",
              "value": "?0"
            },
            {
              "name": "sec-ch-ua-platform",
              "value": "\"Windows\""
            },
            {
              "name": "sec-fetch-dest",
              "value": "empty"
            },
            {
              "name": "sec-fetch-mode",
              "value": "cors"
            },
            {
              "name": "sec-fetch-site",
              "value": "same-origin"
            },
            {
              "name": "user-agent",
              "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
            },
            {
              "name": "x-requested-with",
              "value": "XMLHttpRequest"
            }
          ],
          "queryString": [],
          "cookies": [
            {
              "name": "cfid",
              "value": "a77c14ea-b954-4cd6-8881-425355292cd0",
              "path": "/",
              "domain": "lake.realtdm.com",
              "expires": "2027-01-12T09:39:57.326Z",
              "httpOnly": true,
              "secure": false
            },
            {
              "name": "cftoken",
              "value": "0",
              "path": "/",
              "domain": "lake.realtdm.com",
              "expires": "2027-01-12T09:39:57.326Z",
              "httpOnly": true,
              "secure": false
            },
            {
              "name": "JSESSIONID",
              "value": "B8F11CC3E5902D2253590DF9A9680431",
              "path": "/",
              "domain": "lake.realtdm.com",
              "expires": "1969-12-31T23:59:59.000Z",
              "httpOnly": true,
              "secure": true
            },
            {
              "name": "AWSALB",
              "value": "i8S6FN3qj0OFv3eYYNM6jqsEo6BlaoaId7N3otH/Up794LN08NzAkDpjODkghQorbRw5AHkuhCVHGGKd3wXbYDy40geJ2CJEfmoNVlBaU3qVM2mMOLT5BLlbosuG",
              "path": "/",
              "domain": "lake.realtdm.com",
              "expires": "2025-12-15T09:40:39.152Z",
              "httpOnly": false,
              "secure": false
            },
            {
              "name": "AWSALBCORS",
              "value": "i8S6FN3qj0OFv3eYYNM6jqsEo6BlaoaId7N3otH/Up794LN08NzAkDpjODkghQorbRw5AHkuhCVHGGKd3wXbYDy40geJ2CJEfmoNVlBaU3qVM2mMOLT5BLlbosuG",
              "path": "/",
              "domain": "lake.realtdm.com",
              "expires": "2025-12-15T09:40:39.152Z",
              "httpOnly": false,
              "secure": true,
              "sameSite": "None"
            }
          ],
          "headersSize": -1,
          "bodySize": 31,
          "postData": {
            "mimeType": "application/x-www-form-urlencoded; charset=UTF-8",
            "text": "caseID=83739&pageNum=1&control=",
            "params": [
              {
                "name": "caseID",
                "value": "83739"
              },
              {
                "name": "pageNum",
                "value": "1"
              },
              {
                "name": "control",
                "value": ""
              }
            ]
          }
        },
        "response": {
          "status": 200,
          "statusText": "",
          "httpVersion": "http/2.0",
          "headers": [
            {
              "name": "content-length",
              "value": "3196"
            },
            {
              "name": "content-type",
              "value": "text/html;charset=UTF-8"
            },
            {
              "name": "date",
              "value": "Mon, 08 Dec 2025 09:41:02 GMT"
            },
            {
              "name": "server",
              "value": "Apache-Coyote/1.1"
            }
          ],
          "cookies": [],
          "content": {
            "size": 3196,
            "mimeType": "text/html",
            "text": "<div class=\"public-titles\"><h2><i class=\"icon icon-list\"></i> Cost Details</h2></div>\n<table class=\"public-totals-table\">\n<thead>\n<th colspan=\"4\">Cost Totals</th>\n</thead>\n<tr>\n<td width=\"25%\" class=\"text-center text-large\">\n<span></span>\n<strong>$75,773.60</strong>\n<div class=\"text-small muted\">Total To Disburse</div>\n</td>\n<td width=\"25%\" class=\"text-center text-large\">\n<span></span>\n<strong>$14,663.15</strong>\n<div class=\"text-small muted\">Cost To Disburse</div>\n</td>\n<td width=\"25%\" class=\"text-center text-large\">\n<span></span>\n<strong>$14,663.15</strong>\n<div class=\"text-small muted\">Cost Disbursed</div>\n</td>\n<td width=\"25%\" class=\"text-center text-large\">\n<span></span>\n<strong>$0.00</strong>\n<div class=\"text-small muted\">Cost Remaining</div>\n</td>\n</tr>\n</table>\n<div class=\"public-disbursements-group\">Cost</div>\n<table class=\"table table-public\">\n<thead>\n<th>Party</th>\n<th width=\"150\">Party Type</th>\n<th width=\"125\" class=\"text-right\">Amount</th>\n</thead>\n<tr>\n<td>KEYS FUNDING LLC - 6023</td>\n<td>APPLICANT</td>\n<td class=\"text-right\">$11,045.00</td>\n</tr>\n<tr>\n<td>Lake County Tax Collector</td>\n<td>TAX COLLECTOR</td>\n<td class=\"text-right\">$3,037.37</td>\n</tr>\n<tr>\n<td>Clerk</td>\n<td>CLERK</td>\n<td class=\"text-right\">$490.70</td>\n</tr>\n<tr>\n<td>Clerk</td>\n<td>CLERK</td>\n<td class=\"text-right\">$30.00</td>\n</tr>\n<tr>\n<td>Clerk</td>\n<td>CLERK</td>\n<td class=\"text-right\">$60.08</td>\n</tr>\n</table>\n<div class=\"public-divider\"></div>\n<div class=\"public-titles\"><h2><i class=\"icon icon-list\"></i> Surplus Details</h2></div>\n<table class=\"public-totals-table\">\n<thead>\n<th colspan=\"4\">Surplus Totals</th>\n</thead>\n<tr>\n<td width=\"25%\" class=\"text-center text-large\">\n<span></span>\n<strong>$61,110.45</strong>\n<div class=\"text-small muted\">Surplus To Disburse</div>\n</td>\n<td width=\"25%\" class=\"text-center text-large\">\n<span></span>\n<strong>$1,015.78</strong>\n<div class=\"text-small muted\">Surplus Fees</div>\n</td>\n<td width=\"25%\" class=\"text-center text-large\">\n<span></span>\n<strong>$0.00</strong>\n<div class=\"text-small muted\">Surplus Disbursed</div>\n</td>\n<td width=\"25%\" class=\"text-center text-large\">\n<span></span>\n<strong>$60,094.67</strong>\n<div class=\"text-small muted\">Surplus Remaining</div>\n</td>\n</tr>\n</table>\n<div class=\"public-disbursements-group\">Registry Fees</div>\n<table class=\"table table-public\">\n<thead>\n<th>Fee</th>\n<th width=\"150\">&nbsp;</th>\n<th width=\"125\" class=\"text-right\">Amount</th>\n</thead>\n<tr>\n<td>Overbid Fee - 3%</td>\n<td></td>\n<td class=\"text-right\">$15.00</td>\n</tr>\n<tr>\n<td>Overbid Fee - 1.5%</td>\n<td></td>\n<td class=\"text-right\">$909.16</td>\n</tr>\n</table>\n<div class=\"public-divider\"></div>\n<div class=\"public-disbursements-group\">Surplus Mailing Cost</div>\n<table class=\"table table-public\">\n<thead>\n<th>Fee</th>\n<th width=\"150\">&nbsp;</th>\n<th width=\"125\" class=\"text-right\">Amount</th>\n</thead>\n<tr>\n<td>Clerk of Court - Surplus Mailing</td>\n<td></td>\n<td class=\"text-right\">$91.62</td>\n</tr>\n</table>\n<div class=\"public-divider\"></div>\n<div class=\"public-disbursements-group\">Government Liens</div>\n<div class=\"public-disbursements-group\">Other Lienholders</div>\n<div class=\"public-disbursements-group\">Previous Owner</div>\n"
          },
          "redirectURL": "",
          "headersSize": -1,
          "bodySize": -1,
          "_transferSize": 3293,
          "_error": null,
          "_fetchedViaServiceWorker": false
        },
        "serverIPAddress": "54.173.58.195",
        "startedDateTime": "2025-12-08T09:41:02.554Z",
        "time": 274.0330000233371,
        "timings": {
          "blocked": 2.7620000136028975,
          "dns": -1,
          "ssl": -1,
          "connect": -1,
          "send": 0.3900000000000001,
          "wait": 269.5650000007786,
          "receive": 1.3160000089555979,
          "_blocked_queueing": 0.5560000136028975,
          "_workerStart": -1,
          "_workerReady": -1,
          "_workerFetchStart": -1,
          "_workerRespondWithSettled": -1
        }
      }
    ]
  }
}