{
  "log": {
    "version": "1.2",
    "creator": {
      "name": "WebInspector",
      "version": "537.36"
    },
    "pages": [
      {
        "startedDateTime": "2025-12-08T09:59:14.385Z",
        "id": "page_11",
        "title": "https://sarasota.realtdm.com/public/cases/details",
        "pageTimings": {
          "onContentLoad": 677.5109999871347,
          "onLoad": 726.260999974329
        }
      }
    ],
    "entries": [
      {
        "_connectionId": "807921",
        "_initiator": {
          "type": "script",
          "stack": {
            "callFrames": [
              {
                "functionName": "send",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 25631
              },
              {
                "functionName": "ajax",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 21519
              },
              {
                "functionName": "m.fn.load",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 28478
              },
              {
                "functionName": "toggleTabs",
                "scriptId": "3760",
                "url": "https://sarasota.realtdm.com/includes/javascript/public/public.js?v=1.0.68.001",
                "lineNumber": 86,
                "columnNumber": 10
              },
              {
                "functionName": "",
                "scriptId": "3760",
                "url": "https://sarasota.realtdm.com/includes/javascript/public/public.js?v=1.0.68.001",
                "lineNumber": 71,
                "columnNumber": 2
              },
              {
                "functionName": "dispatch",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 2,
                "columnNumber": 8548
              },
              {
                "functionName": "r.handle",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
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
        "pageref": "page_11",
        "request": {
          "method": "POST",
          "url": "https://sarasota.realtdm.com/public/cases/dspCaseSummary",
          "httpVersion": "http/2.0",
          "headers": [
            {
              "name": ":authority",
              "value": "sarasota.realtdm.com"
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
              "value": "cfid=46bfdad8-b98d-4d44-98a4-9a6a8023e89e; cftoken=0; JSESSIONID=5EA1B33662AC316264C781B8826791B2; AWSALB=dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2; AWSALBCORS=dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2"
            },
            {
              "name": "dnt",
              "value": "1"
            },
            {
              "name": "origin",
              "value": "https://sarasota.realtdm.com"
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
              "value": "https://sarasota.realtdm.com/public/cases/details"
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
              "value": "46bfdad8-b98d-4d44-98a4-9a6a8023e89e",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2027-01-12T09:56:46.148Z",
              "httpOnly": true,
              "secure": false
            },
            {
              "name": "cftoken",
              "value": "0",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2027-01-12T09:56:46.148Z",
              "httpOnly": true,
              "secure": false
            },
            {
              "name": "JSESSIONID",
              "value": "5EA1B33662AC316264C781B8826791B2",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "1969-12-31T23:59:59.000Z",
              "httpOnly": true,
              "secure": true
            },
            {
              "name": "AWSALB",
              "value": "dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2025-12-15T09:59:15.100Z",
              "httpOnly": false,
              "secure": false
            },
            {
              "name": "AWSALBCORS",
              "value": "dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2025-12-15T09:59:15.100Z",
              "httpOnly": false,
              "secure": true,
              "sameSite": "None"
            }
          ],
          "headersSize": -1,
          "bodySize": 31,
          "postData": {
            "mimeType": "application/x-www-form-urlencoded; charset=UTF-8",
            "text": "caseID=82654&pageNum=1&control=",
            "params": [
              {
                "name": "caseID",
                "value": "82654"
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
              "value": "959"
            },
            {
              "name": "content-type",
              "value": "text/html;charset=UTF-8"
            },
            {
              "name": "date",
              "value": "Mon, 08 Dec 2025 10:00:29 GMT"
            },
            {
              "name": "server",
              "value": "Apache-Coyote/1.1"
            }
          ],
          "cookies": [],
          "content": {
            "size": 959,
            "mimeType": "text/html",
            "text": "<div class=\"\" id=\"caseSummary\">\n<div class=\"public-titles\"><h1>Case Summary</h1></div>\n<div class=\"toggle-container\" id=\"summarySummary\">\n<table class=\"table no-borders toggle-container-content\">\n<tr>\n<td width=\"150\" class=\"text-right\"><strong>App Receive Date</strong></td>\n<td>July 10, 2025</td>\n</tr>\n<tr>\n<td class=\"text-right\"><strong>Sale Date</strong></td>\n<td>\nOctober 28, 2025\n</td>\n</tr>\n<tr>\n<td width=\"100\" class=\"text-right\"><strong>Publish Date(s)</strong></td>\n<td>\n1 - September 19, 2025<br/>\n2 - September 26, 2025<br/>\n3 - October 3, 2025<br/>\n4 - October 10, 2025\n</td>\n</tr>\n<tr>\n<td class=\"text-right\"><strong>Property Address</strong></td>\n<td>\n236 SHAMROCK BLVD<br />\nVENICE, FL 34293\n</td>\n</tr>\n<tr>\n<td width=\"100\" class=\"text-right\"><strong>Homestead</strong></td>\n<td>\nNo\n</td>\n</tr>\n<tr>\n<td width=\"100\" class=\"text-right\"><strong>Legal Description</strong></td>\n<td>\nLOT 1 VENICE GARDENS UNIT 1\n</td>\n</tr>\n</table>\n</div>\n</div>"
          },
          "redirectURL": "",
          "headersSize": -1,
          "bodySize": -1,
          "_transferSize": 1055,
          "_error": null,
          "_fetchedViaServiceWorker": false
        },
        "serverIPAddress": "52.0.11.115",
        "startedDateTime": "2025-12-08T10:00:29.543Z",
        "time": 217.90899999905378,
        "timings": {
          "blocked": 1.2949999904260039,
          "dns": -1,
          "ssl": -1,
          "connect": -1,
          "send": 0.474,
          "wait": 215.5679999896083,
          "receive": 0.5720000190194696,
          "_blocked_queueing": 0.5949999904260039,
          "_workerStart": -1,
          "_workerReady": -1,
          "_workerFetchStart": -1,
          "_workerRespondWithSettled": -1
        }
      },
      {
        "_connectionId": "807921",
        "_initiator": {
          "type": "script",
          "stack": {
            "callFrames": [
              {
                "functionName": "send",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 25631
              },
              {
                "functionName": "ajax",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 21519
              },
              {
                "functionName": "m.fn.load",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 28478
              },
              {
                "functionName": "toggleTabs",
                "scriptId": "3760",
                "url": "https://sarasota.realtdm.com/includes/javascript/public/public.js?v=1.0.68.001",
                "lineNumber": 86,
                "columnNumber": 10
              },
              {
                "functionName": "",
                "scriptId": "3760",
                "url": "https://sarasota.realtdm.com/includes/javascript/public/public.js?v=1.0.68.001",
                "lineNumber": 71,
                "columnNumber": 2
              },
              {
                "functionName": "dispatch",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 2,
                "columnNumber": 8548
              },
              {
                "functionName": "r.handle",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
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
        "pageref": "page_11",
        "request": {
          "method": "POST",
          "url": "https://sarasota.realtdm.com/public/cases/dspCaseParties",
          "httpVersion": "http/2.0",
          "headers": [
            {
              "name": ":authority",
              "value": "sarasota.realtdm.com"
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
              "value": "cfid=46bfdad8-b98d-4d44-98a4-9a6a8023e89e; cftoken=0; JSESSIONID=5EA1B33662AC316264C781B8826791B2; AWSALB=dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2; AWSALBCORS=dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2"
            },
            {
              "name": "dnt",
              "value": "1"
            },
            {
              "name": "origin",
              "value": "https://sarasota.realtdm.com"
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
              "value": "https://sarasota.realtdm.com/public/cases/details"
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
              "value": "46bfdad8-b98d-4d44-98a4-9a6a8023e89e",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2027-01-12T09:56:46.148Z",
              "httpOnly": true,
              "secure": false
            },
            {
              "name": "cftoken",
              "value": "0",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2027-01-12T09:56:46.148Z",
              "httpOnly": true,
              "secure": false
            },
            {
              "name": "JSESSIONID",
              "value": "5EA1B33662AC316264C781B8826791B2",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "1969-12-31T23:59:59.000Z",
              "httpOnly": true,
              "secure": true
            },
            {
              "name": "AWSALB",
              "value": "dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2025-12-15T09:59:15.100Z",
              "httpOnly": false,
              "secure": false
            },
            {
              "name": "AWSALBCORS",
              "value": "dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2025-12-15T09:59:15.100Z",
              "httpOnly": false,
              "secure": true,
              "sameSite": "None"
            }
          ],
          "headersSize": -1,
          "bodySize": 31,
          "postData": {
            "mimeType": "application/x-www-form-urlencoded; charset=UTF-8",
            "text": "caseID=82654&pageNum=1&control=",
            "params": [
              {
                "name": "caseID",
                "value": "82654"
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
              "value": "3667"
            },
            {
              "name": "content-type",
              "value": "text/html;charset=UTF-8"
            },
            {
              "name": "date",
              "value": "Mon, 08 Dec 2025 10:00:31 GMT"
            },
            {
              "name": "server",
              "value": "Apache-Coyote/1.1"
            }
          ],
          "cookies": [],
          "content": {
            "size": 3667,
            "mimeType": "text/html",
            "text": "<div class=\"public-titles\">\n<div class=\"public-pagination\">\n<span class=\"muted text-small\">Found 17 records on 2 pages</span>\n<div class=\"btn-group\">\n<a href=\"javascript:void(0)\" class=\"btn dropdown-toggle\" data-toggle=\"dropdown\">\nPage 1 of 2\n<span class=\"caret\"></span>\n</a>\n<ul class=\"dropdown-menu text-left\">\n<li><a href=\"javascript:void(0)\" class=\"public-pagination-page\" data-pagenumber=\"1\"><strong>Page 1</strong> of 2</a></li>\n<li><a href=\"javascript:void(0)\" class=\"public-pagination-page\" data-pagenumber=\"2\"><strong>Page 2</strong> of 2</a></li>\n</ul>\n</div>\n</div>\n<h1>Case Parties</h1>\n</div>\n<table class=\"table table-public\">\n<thead>\n<th width=\"250\">Name</th>\n<th width=\"150\">Party Type</th>\n<th>Street Address</th>\n<th>City</th>\n<th>State</th>\n<th>Zip</th>\n<th>Country</th>\n</thead>\n<tr>\n<td>\nCROOKER CHERYL\n</td>\n<td class=\"text-small\">OWNER</td>\n<td class=\"text-small\">1567 ST ROUTE 133 </td>\n<td class=\"text-small\">BETHEL</td>\n<td class=\"text-small\">OH</td>\n<td class=\"text-small\">45106</td>\n<td class=\"text-small\">United States</td>\n</tr>\n<tr>\n<td>\nCROOKER CHERYL W.\n</td>\n<td class=\"text-small\">OWNER</td>\n<td class=\"text-small\">62 SHADY LANE </td>\n<td class=\"text-small\">AMELIA</td>\n<td class=\"text-small\">OH</td>\n<td class=\"text-small\">45102</td>\n<td class=\"text-small\">United States</td>\n</tr>\n<tr>\n<td>\nFISCHVOGT TAMMY W\n</td>\n<td class=\"text-small\">OWNER</td>\n<td class=\"text-small\">1187 WILSON DUNHAM HILL RD </td>\n<td class=\"text-small\">NEW RICHMOND</td>\n<td class=\"text-small\">OH</td>\n<td class=\"text-small\">45157</td>\n<td class=\"text-small\">United States</td>\n</tr>\n<tr>\n<td>\nBLOOMFIELD-COMBS SANDRA K\n</td>\n<td class=\"text-small\">OWNER</td>\n<td class=\"text-small\">1187 WILSON DUNHAM HILL RD </td>\n<td class=\"text-small\">NEW RICHMOND</td>\n<td class=\"text-small\">OH</td>\n<td class=\"text-small\">45157-9167</td>\n<td class=\"text-small\">United States</td>\n</tr>\n<tr>\n<td>\nBLOOMFIELD SUSAN\n</td>\n<td class=\"text-small\">OWNER</td>\n<td class=\"text-small\">1187 WILSON DUNHAM HILL RD </td>\n<td class=\"text-small\">NEW RICHMOND</td>\n<td class=\"text-small\">OH</td>\n<td class=\"text-small\">45157-9167</td>\n<td class=\"text-small\">United States</td>\n</tr>\n<tr>\n<td>\nFISCHVOGT TAMMY W.\n</td>\n<td class=\"text-small\">OWNER</td>\n<td class=\"text-small\">3461 LOCUST DRIVE </td>\n<td class=\"text-small\">AMELIA</td>\n<td class=\"text-small\">OH</td>\n<td class=\"text-small\">45102</td>\n<td class=\"text-small\">United States</td>\n</tr>\n<tr>\n<td>\nFISCHVOGT TAMMY\n</td>\n<td class=\"text-small\">OWNER</td>\n<td class=\"text-small\">11 MEADOWLANE DR </td>\n<td class=\"text-small\">AMELIA</td>\n<td class=\"text-small\">OH</td>\n<td class=\"text-small\">45102-1863</td>\n<td class=\"text-small\">United States</td>\n</tr>\n<tr>\n<td>\nBLOOMFIELD-JEWELL LINDA\n</td>\n<td class=\"text-small\">OWNER</td>\n<td class=\"text-small\">1187 WILSON DUNHAM HILL RD </td>\n<td class=\"text-small\">NEW RICHMOND</td>\n<td class=\"text-small\">OH</td>\n<td class=\"text-small\">45157-9167</td>\n<td class=\"text-small\">United States</td>\n</tr>\n<tr>\n<td>\nBLOOMFIELD MICHAEL\n</td>\n<td class=\"text-small\">OWNER</td>\n<td class=\"text-small\">1187 WILSON DUNHAM HILL RD </td>\n<td class=\"text-small\">NEW RICHMOND</td>\n<td class=\"text-small\">OH</td>\n<td class=\"text-small\">45157-9167</td>\n<td class=\"text-small\">United States</td>\n</tr>\n<tr>\n<td>\nBLOOMFIELD WILLIAM A\n</td>\n<td class=\"text-small\">OWNER</td>\n<td class=\"text-small\">1187 WILSON DUNHAM HILL RD </td>\n<td class=\"text-small\">NEW RICHMOND</td>\n<td class=\"text-small\">OH</td>\n<td class=\"text-small\">45157-9167</td>\n<td class=\"text-small\">United States</td>\n</tr>\n</table>\n<script type=\"text/javascript\">\n$(function () {\n$(\"[data-toggle='tooltip']\").tooltip();\n});\n</script>"
          },
          "redirectURL": "",
          "headersSize": -1,
          "bodySize": -1,
          "_transferSize": 3764,
          "_error": null,
          "_fetchedViaServiceWorker": false
        },
        "serverIPAddress": "52.0.11.115",
        "startedDateTime": "2025-12-08T10:00:31.671Z",
        "time": 140.92299999902025,
        "timings": {
          "blocked": 1.170000006498769,
          "dns": -1,
          "ssl": -1,
          "connect": -1,
          "send": 0.387,
          "wait": 138.13499999051353,
          "receive": 1.2310000020079315,
          "_blocked_queueing": 0.5780000064987689,
          "_workerStart": -1,
          "_workerReady": -1,
          "_workerFetchStart": -1,
          "_workerRespondWithSettled": -1
        }
      },
      {
        "_connectionId": "807921",
        "_initiator": {
          "type": "script",
          "stack": {
            "callFrames": [
              {
                "functionName": "send",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 25631
              },
              {
                "functionName": "ajax",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 21519
              },
              {
                "functionName": "m.fn.load",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 28478
              },
              {
                "functionName": "toggleTabs",
                "scriptId": "3760",
                "url": "https://sarasota.realtdm.com/includes/javascript/public/public.js?v=1.0.68.001",
                "lineNumber": 86,
                "columnNumber": 10
              },
              {
                "functionName": "",
                "scriptId": "3760",
                "url": "https://sarasota.realtdm.com/includes/javascript/public/public.js?v=1.0.68.001",
                "lineNumber": 71,
                "columnNumber": 2
              },
              {
                "functionName": "dispatch",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 2,
                "columnNumber": 8548
              },
              {
                "functionName": "r.handle",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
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
        "pageref": "page_11",
        "request": {
          "method": "POST",
          "url": "https://sarasota.realtdm.com/public/cases/dspCaseFunds",
          "httpVersion": "http/2.0",
          "headers": [
            {
              "name": ":authority",
              "value": "sarasota.realtdm.com"
            },
            {
              "name": ":method",
              "value": "POST"
            },
            {
              "name": ":path",
              "value": "/public/cases/dspCaseFunds"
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
              "value": "cfid=46bfdad8-b98d-4d44-98a4-9a6a8023e89e; cftoken=0; JSESSIONID=5EA1B33662AC316264C781B8826791B2; AWSALB=dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2; AWSALBCORS=dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2"
            },
            {
              "name": "dnt",
              "value": "1"
            },
            {
              "name": "origin",
              "value": "https://sarasota.realtdm.com"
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
              "value": "https://sarasota.realtdm.com/public/cases/details"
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
              "value": "46bfdad8-b98d-4d44-98a4-9a6a8023e89e",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2027-01-12T09:56:46.148Z",
              "httpOnly": true,
              "secure": false
            },
            {
              "name": "cftoken",
              "value": "0",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2027-01-12T09:56:46.148Z",
              "httpOnly": true,
              "secure": false
            },
            {
              "name": "JSESSIONID",
              "value": "5EA1B33662AC316264C781B8826791B2",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "1969-12-31T23:59:59.000Z",
              "httpOnly": true,
              "secure": true
            },
            {
              "name": "AWSALB",
              "value": "dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2025-12-15T09:59:15.100Z",
              "httpOnly": false,
              "secure": false
            },
            {
              "name": "AWSALBCORS",
              "value": "dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2025-12-15T09:59:15.100Z",
              "httpOnly": false,
              "secure": true,
              "sameSite": "None"
            }
          ],
          "headersSize": -1,
          "bodySize": 31,
          "postData": {
            "mimeType": "application/x-www-form-urlencoded; charset=UTF-8",
            "text": "caseID=82654&pageNum=1&control=",
            "params": [
              {
                "name": "caseID",
                "value": "82654"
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
              "value": "3940"
            },
            {
              "name": "content-type",
              "value": "text/html;charset=UTF-8"
            },
            {
              "name": "date",
              "value": "Mon, 08 Dec 2025 10:00:35 GMT"
            },
            {
              "name": "server",
              "value": "Apache-Coyote/1.1"
            }
          ],
          "cookies": [],
          "content": {
            "size": 3940,
            "mimeType": "text/html",
            "text": "<div class=\"public-titles\"><h1>Case Funds</h1></div>\n<div class=\"public-subtitles\">deposits</div>\n<table class=\"table table-public\">\n<thead>\n<th>Item</th>\n<th width=\"75\" class=\"text-right\">Amt Due</th>\n<th width=\"75\" class=\"text-right\">Amt Paid</th>\n<th width=\"75\" class=\"text-right\">Received</th>\n</thead>\n<tr>\n<td>\nCase Payment\n<i class=\"icon icon-ok icon-dim\"></i>\n</td>\n<td class=\"text-right\">$500.00</td>\n<td class=\"text-right\">$500.00</td>\n<td class=\"text-right\">07/10/2025</td>\n</tr>\n<tr>\n<td class=\"text-right\">Totals:</td>\n<td width=\"75\" class=\"text-right\"><strong>$500.00</strong></td>\n<td width=\"75\" class=\"text-right text-success\"><strong>$500.00</strong></td>\n<td width=\"75\">&nbsp;</td>\n</tr>\n</table>\n<div class=\"public-subtitles\">payments</div>\n<div class=\"toggle-container\" id=\"fundsPayments\">\n<table class=\"table table-public\">\n<thead>\n<th>Item</th>\n<th width=\"75\" class=\"text-right\">Amt Due</th>\n<th width=\"75\" class=\"text-right\">Amt Paid</th>\n<th width=\"75\" class=\"text-right\">Received</th>\n</thead>\n<tr>\n<td>\nClerk of Court - Mailing Cost\n<i class=\"icon icon-ok icon-dim\"></i>\n</td>\n<td class=\"text-right\">$134.40</td>\n<td class=\"text-right\">$134.40</td>\n<td class=\"text-right\">09/12/2025</td>\n</tr>\n<tr>\n<td>\nClerk of Court - NOA Recording Fee\n<i class=\"icon icon-ok icon-dim\"></i>\n</td>\n<td class=\"text-right\">$10.00</td>\n<td class=\"text-right\">$10.00</td>\n<td class=\"text-right\">09/12/2025</td>\n</tr>\n<tr>\n<td>\nClerk of Court - Statutory Fee\n<i class=\"icon icon-ok icon-dim\"></i>\n</td>\n<td class=\"text-right\">$60.00</td>\n<td class=\"text-right\">$60.00</td>\n<td class=\"text-right\">07/10/2025</td>\n</tr>\n<tr>\n<td>\nElectronic Auction Fee\n<i class=\"icon icon-ok icon-dim\"></i>\n</td>\n<td class=\"text-right\">$95.00</td>\n<td class=\"text-right\">$95.00</td>\n<td class=\"text-right\">07/10/2025</td>\n</tr>\n<tr>\n<td>\nGannett Florida LocaliQ\n<i class=\"icon icon-ok icon-dim\"></i>\n</td>\n<td class=\"text-right\">$35.00</td>\n<td class=\"text-right\">$35.00</td>\n<td class=\"text-right\">09/12/2025</td>\n</tr>\n<tr>\n<td>\nSarasota County Sheriff\n<i class=\"icon icon-ok icon-dim\"></i>\n</td>\n<td class=\"text-right\">$40.00</td>\n<td class=\"text-right\">$40.00</td>\n<td class=\"text-right\">09/23/2025</td>\n</tr>\n<tr>\n<td class=\"text-right\">Totals:</td>\n<td width=\"75\" class=\"text-right\"><strong>$374.40</strong></td>\n<td width=\"75\" class=\"text-right text-success\"><strong>$374.40</strong></td>\n<td width=\"75\">&nbsp;</td>\n</tr>\n</table>\n</div>\n<div class=\"public-subtitles\">disbursements</div>\n<div class=\"toggle-container\" id=\"fundsDisbursements\">\n<table class=\"table table-public\">\n<thead>\n<th>Item</th>\n<th width=\"75\" class=\"text-right\">Amt Due</th>\n<th width=\"75\" class=\"text-right\">Amt Paid</th>\n<th width=\"75\" class=\"text-right\">Received</th>\n</thead>\n<tr>\n<td>\nDISB_SOLD_BID_APP_REF\n<i class=\"icon icon-ok icon-dim\"></i>\n</td>\n<td class=\"text-right\">$8,287.95</td>\n<td class=\"text-right\">$8,287.95</td>\n<td class=\"text-right\">10/29/2025</td>\n</tr>\n<tr>\n<td>\nDISB_SOLD_BID_DOCSTAMPS\n<i class=\"icon icon-ok icon-dim\"></i>\n</td>\n<td class=\"text-right\">$370.30</td>\n<td class=\"text-right\">$370.30</td>\n<td class=\"text-right\">10/29/2025</td>\n</tr>\n<tr>\n<td>\nDISB_SOLD_BID_RECFEE\n<i class=\"icon icon-ok icon-dim\"></i>\n</td>\n<td class=\"text-right\">$28.50</td>\n<td class=\"text-right\">$28.50</td>\n<td class=\"text-right\">10/29/2025</td>\n</tr>\n<tr>\n<td>\nDISB_SOLD_BID_TC\n<i class=\"icon icon-ok icon-dim\"></i>\n</td>\n<td class=\"text-right\">$0.00</td>\n<td class=\"text-right\">$0.00</td>\n<td class=\"text-right\">10/29/2025</td>\n</tr>\n<tr>\n<td>\nREFUND_WINNINGBIDDER\n<i class=\"icon icon-ok icon-dim\"></i>\n</td>\n<td class=\"text-right\">$125.60</td>\n<td class=\"text-right\">$125.60</td>\n<td class=\"text-right\">10/29/2025</td>\n</tr>\n<tr>\n<td class=\"text-right\">Totals:</td>\n<td width=\"75\" class=\"text-right\"><strong>$8,812.35</strong></td>\n<td width=\"75\" class=\"text-right text-success\"><strong>$8,812.35</strong></td>\n<td width=\"75\">&nbsp;</td>\n</tr>\n</table>\n</div>\n"
          },
          "redirectURL": "",
          "headersSize": -1,
          "bodySize": -1,
          "_transferSize": 4037,
          "_error": null,
          "_fetchedViaServiceWorker": false
        },
        "serverIPAddress": "52.0.11.115",
        "startedDateTime": "2025-12-08T10:00:34.536Z",
        "time": 324.35300000361167,
        "timings": {
          "blocked": 1.435000010561198,
          "dns": -1,
          "ssl": -1,
          "connect": -1,
          "send": 0.45999999999999996,
          "wait": 322.02599999232217,
          "receive": 0.43200000072829425,
          "_blocked_queueing": 0.590000010561198,
          "_workerStart": -1,
          "_workerReady": -1,
          "_workerFetchStart": -1,
          "_workerRespondWithSettled": -1
        }
      },
      {
        "_connectionId": "807921",
        "_initiator": {
          "type": "script",
          "stack": {
            "callFrames": [
              {
                "functionName": "send",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 25631
              },
              {
                "functionName": "ajax",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 21519
              },
              {
                "functionName": "m.fn.load",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 28478
              },
              {
                "functionName": "toggleTabs",
                "scriptId": "3760",
                "url": "https://sarasota.realtdm.com/includes/javascript/public/public.js?v=1.0.68.001",
                "lineNumber": 86,
                "columnNumber": 10
              },
              {
                "functionName": "",
                "scriptId": "3760",
                "url": "https://sarasota.realtdm.com/includes/javascript/public/public.js?v=1.0.68.001",
                "lineNumber": 71,
                "columnNumber": 2
              },
              {
                "functionName": "dispatch",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 2,
                "columnNumber": 8548
              },
              {
                "functionName": "r.handle",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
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
        "pageref": "page_11",
        "request": {
          "method": "POST",
          "url": "https://sarasota.realtdm.com/public/cases/dspNotifications",
          "httpVersion": "http/2.0",
          "headers": [
            {
              "name": ":authority",
              "value": "sarasota.realtdm.com"
            },
            {
              "name": ":method",
              "value": "POST"
            },
            {
              "name": ":path",
              "value": "/public/cases/dspNotifications"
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
              "value": "cfid=46bfdad8-b98d-4d44-98a4-9a6a8023e89e; cftoken=0; JSESSIONID=5EA1B33662AC316264C781B8826791B2; AWSALB=dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2; AWSALBCORS=dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2"
            },
            {
              "name": "dnt",
              "value": "1"
            },
            {
              "name": "origin",
              "value": "https://sarasota.realtdm.com"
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
              "value": "https://sarasota.realtdm.com/public/cases/details"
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
              "value": "46bfdad8-b98d-4d44-98a4-9a6a8023e89e",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2027-01-12T09:56:46.148Z",
              "httpOnly": true,
              "secure": false
            },
            {
              "name": "cftoken",
              "value": "0",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2027-01-12T09:56:46.148Z",
              "httpOnly": true,
              "secure": false
            },
            {
              "name": "JSESSIONID",
              "value": "5EA1B33662AC316264C781B8826791B2",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "1969-12-31T23:59:59.000Z",
              "httpOnly": true,
              "secure": true
            },
            {
              "name": "AWSALB",
              "value": "dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2025-12-15T09:59:15.100Z",
              "httpOnly": false,
              "secure": false
            },
            {
              "name": "AWSALBCORS",
              "value": "dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2025-12-15T09:59:15.100Z",
              "httpOnly": false,
              "secure": true,
              "sameSite": "None"
            }
          ],
          "headersSize": -1,
          "bodySize": 31,
          "postData": {
            "mimeType": "application/x-www-form-urlencoded; charset=UTF-8",
            "text": "caseID=82654&pageNum=1&control=",
            "params": [
              {
                "name": "caseID",
                "value": "82654"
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
              "value": "3836"
            },
            {
              "name": "content-type",
              "value": "text/html;charset=UTF-8"
            },
            {
              "name": "date",
              "value": "Mon, 08 Dec 2025 10:00:36 GMT"
            },
            {
              "name": "server",
              "value": "Apache-Coyote/1.1"
            }
          ],
          "cookies": [],
          "content": {
            "size": 3836,
            "mimeType": "text/html",
            "text": "<div class=\"public-titles\">\n<h1>Case Notifications</h1>\nSelect the notification from the options below to view all parties that recieved that notification.\n</div>\n<div class=\"public-pills\">\n<ul class=\"nav nav-pills\">\n<li class=\"current\">\n<a href=\"javascript:void(0)\" data-document-code=\"NOA_PARTIES\" class=\"text-center\"><i class=\"icon icon-file \"></i> NOA Parties</a>\n</li>\n<li class=\"\">\n<a href=\"javascript:void(0)\" data-document-code=\"NOA_PUBLISHER\" class=\"text-center\"><i class=\"icon icon-file icon-dim\"></i> NOA Publisher</a>\n</li>\n<li class=\"\">\n<a href=\"javascript:void(0)\" data-document-code=\"SHERIFF_LETTER\" class=\"text-center\"><i class=\"icon icon-file icon-dim\"></i> Sheriff Letter</a>\n</li>\n<li class=\"\">\n<a href=\"javascript:void(0)\" data-document-code=\"SURPLUS_LETTER\" class=\"text-center\"><i class=\"icon icon-file icon-dim\"></i> Surplus Letter</a>\n</li>\n</ul>\n</div>\n<div class=\"padding10\">\n<div class=\"public-pagination\">\n<span class=\"muted text-small\">Found 28 records on 3 pages</span>\n<div class=\"btn-group\">\n<a href=\"javascript:void(0)\" class=\"btn dropdown-toggle\" data-toggle=\"dropdown\">\nPage 1 of 3\n<span class=\"caret\"></span>\n</a>\n<ul class=\"dropdown-menu text-left\">\n<li><a href=\"javascript:void(0)\" class=\"public-pagination-page\" data-pagenumber=\"1\"><strong>Page 1</strong> of 3</a></li>\n<li><a href=\"javascript:void(0)\" class=\"public-pagination-page\" data-pagenumber=\"2\"><strong>Page 2</strong> of 3</a></li>\n<li><a href=\"javascript:void(0)\" class=\"public-pagination-page\" data-pagenumber=\"3\"><strong>Page 3</strong> of 3</a></li>\n</ul>\n</div>\n</div>\n</div>\n<div class=\"padding5\">&nbsp;</div>\n<table class=\"table table-public\">\n<thead>\n<th width=\"300\">Party Name</th>\n<th>Party Address</th>\n<th width=\"120\" class=\"text-right\">Delivery Type</th>\n</thead>\n<tr>\n<td>BLOOMFIELD BRYAN B <span class=\"text-small muted\">(OWNER)</span></td>\n<td>1187 WILSON DUNHAM HILL RD NEW RICHMOND OH, 45157-9167 United States</td>\n<td class=\"text-right\">Certified Mail</td>\n</tr>\n<tr>\n<td>BLOOMFIELD BRYAN B <span class=\"text-small muted\">(OWNER)</span></td>\n<td>1187 WILSON DUNHAM HILL RD NEW RICHMOND OH, 45157-9167 United States</td>\n<td class=\"text-right\">Regular Mail</td>\n</tr>\n<tr>\n<td>BLOOMFIELD MICHAEL <span class=\"text-small muted\">(OWNER)</span></td>\n<td>1187 WILSON DUNHAM HILL RD NEW RICHMOND OH, 45157-9167 United States</td>\n<td class=\"text-right\">Regular Mail</td>\n</tr>\n<tr>\n<td>BLOOMFIELD MICHAEL <span class=\"text-small muted\">(OWNER)</span></td>\n<td>1187 WILSON DUNHAM HILL RD NEW RICHMOND OH, 45157-9167 United States</td>\n<td class=\"text-right\">Certified Mail</td>\n</tr>\n<tr>\n<td>BLOOMFIELD SUSAN <span class=\"text-small muted\">(OWNER)</span></td>\n<td>1187 WILSON DUNHAM HILL RD NEW RICHMOND OH, 45157-9167 United States</td>\n<td class=\"text-right\">Certified Mail</td>\n</tr>\n<tr>\n<td>BLOOMFIELD SUSAN <span class=\"text-small muted\">(OWNER)</span></td>\n<td>1187 WILSON DUNHAM HILL RD NEW RICHMOND OH, 45157-9167 United States</td>\n<td class=\"text-right\">Regular Mail</td>\n</tr>\n<tr>\n<td>BLOOMFIELD VERNON M <span class=\"text-small muted\">(OWNER)</span></td>\n<td>1187 WILSON DUNHAM HILL RD NEW RICHMOND OH, 45157-9167 United States</td>\n<td class=\"text-right\">Certified Mail</td>\n</tr>\n<tr>\n<td>BLOOMFIELD VERNON M <span class=\"text-small muted\">(OWNER)</span></td>\n<td>1187 WILSON DUNHAM HILL RD NEW RICHMOND OH, 45157-9167 United States</td>\n<td class=\"text-right\">Regular Mail</td>\n</tr>\n<tr>\n<td>BLOOMFIELD WILLIAM A <span class=\"text-small muted\">(OWNER)</span></td>\n<td>1187 WILSON DUNHAM HILL RD NEW RICHMOND OH, 45157-9167 United States</td>\n<td class=\"text-right\">Regular Mail</td>\n</tr>\n<tr>\n<td>BLOOMFIELD WILLIAM A <span class=\"text-small muted\">(OWNER)</span></td>\n<td>1187 WILSON DUNHAM HILL RD NEW RICHMOND OH, 45157-9167 United States</td>\n<td class=\"text-right\">Certified Mail</td>\n</tr>\n</table>\n"
          },
          "redirectURL": "",
          "headersSize": -1,
          "bodySize": -1,
          "_transferSize": 3933,
          "_error": null,
          "_fetchedViaServiceWorker": false
        },
        "serverIPAddress": "52.0.11.115",
        "startedDateTime": "2025-12-08T10:00:36.338Z",
        "time": 161.86500000185333,
        "timings": {
          "blocked": 1.5610000026337802,
          "dns": -1,
          "ssl": -1,
          "connect": -1,
          "send": 0.7569999999999999,
          "wait": 158.6749999950547,
          "receive": 0.8720000041648746,
          "_blocked_queueing": 0.8030000026337802,
          "_workerStart": -1,
          "_workerReady": -1,
          "_workerFetchStart": -1,
          "_workerRespondWithSettled": -1
        }
      },
      {
        "_connectionId": "807921",
        "_initiator": {
          "type": "script",
          "stack": {
            "callFrames": [
              {
                "functionName": "send",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 25631
              },
              {
                "functionName": "ajax",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 21519
              },
              {
                "functionName": "m.fn.load",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 28478
              },
              {
                "functionName": "toggleTabs",
                "scriptId": "3760",
                "url": "https://sarasota.realtdm.com/includes/javascript/public/public.js?v=1.0.68.001",
                "lineNumber": 86,
                "columnNumber": 10
              },
              {
                "functionName": "",
                "scriptId": "3760",
                "url": "https://sarasota.realtdm.com/includes/javascript/public/public.js?v=1.0.68.001",
                "lineNumber": 71,
                "columnNumber": 2
              },
              {
                "functionName": "dispatch",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 2,
                "columnNumber": 8548
              },
              {
                "functionName": "r.handle",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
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
        "pageref": "page_11",
        "request": {
          "method": "POST",
          "url": "https://sarasota.realtdm.com/public/cases/dspFees",
          "httpVersion": "http/2.0",
          "headers": [
            {
              "name": ":authority",
              "value": "sarasota.realtdm.com"
            },
            {
              "name": ":method",
              "value": "POST"
            },
            {
              "name": ":path",
              "value": "/public/cases/dspFees"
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
              "value": "cfid=46bfdad8-b98d-4d44-98a4-9a6a8023e89e; cftoken=0; JSESSIONID=5EA1B33662AC316264C781B8826791B2; AWSALB=dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2; AWSALBCORS=dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2"
            },
            {
              "name": "dnt",
              "value": "1"
            },
            {
              "name": "origin",
              "value": "https://sarasota.realtdm.com"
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
              "value": "https://sarasota.realtdm.com/public/cases/details"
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
              "value": "46bfdad8-b98d-4d44-98a4-9a6a8023e89e",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2027-01-12T09:56:46.148Z",
              "httpOnly": true,
              "secure": false
            },
            {
              "name": "cftoken",
              "value": "0",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2027-01-12T09:56:46.148Z",
              "httpOnly": true,
              "secure": false
            },
            {
              "name": "JSESSIONID",
              "value": "5EA1B33662AC316264C781B8826791B2",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "1969-12-31T23:59:59.000Z",
              "httpOnly": true,
              "secure": true
            },
            {
              "name": "AWSALB",
              "value": "dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2025-12-15T09:59:15.100Z",
              "httpOnly": false,
              "secure": false
            },
            {
              "name": "AWSALBCORS",
              "value": "dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2025-12-15T09:59:15.100Z",
              "httpOnly": false,
              "secure": true,
              "sameSite": "None"
            }
          ],
          "headersSize": -1,
          "bodySize": 31,
          "postData": {
            "mimeType": "application/x-www-form-urlencoded; charset=UTF-8",
            "text": "caseID=82654&pageNum=1&control=",
            "params": [
              {
                "name": "caseID",
                "value": "82654"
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
              "value": "5818"
            },
            {
              "name": "content-type",
              "value": "text/html;charset=UTF-8"
            },
            {
              "name": "date",
              "value": "Mon, 08 Dec 2025 10:00:38 GMT"
            },
            {
              "name": "server",
              "value": "Apache-Coyote/1.1"
            }
          ],
          "cookies": [],
          "content": {
            "size": 5818,
            "mimeType": "text/html",
            "text": "<div class=\"public-titles\"><h1>Case Fees</h1></div>\n<table class=\"table table-public\">\n<tr>\n<td colspan=\"2\" class=\"public-subtitles\">Case Fees</td>\n</tr>\n<tr>\n<td class=\"public-sections\"><span class=\"text-normal\">Amounts Certified by Tax Collector</span></td>\n<td class=\"public-sections text-right\"><span class=\"text-normal\">Amount</span></td>\n</tr>\n<tr>\n<td>Total of all Certificates in Applicant's Possession and Cost of the Certificates Redeemed by Applicant or included (County)</td>\n<td class=\"text-right\">$7,043.82</td>\n</tr>\n<tr>\n<td>Total of Delinquent Taxes Paid by Tax Deed Applicant</td>\n<td class=\"text-right\">$0.00</td>\n</tr>\n<tr>\n<td>Total of Current Taxes Paid by Tax Deed Applicant</td>\n<td class=\"text-right\">$0.00</td>\n</tr>\n<tr>\n<td>Ownership and Encumbrance Report Fee</td>\n<td class=\"text-right\">$125.00</td>\n</tr>\n<tr>\n<td>Tax Deed Application Fee</td>\n<td class=\"text-right\">$150.00</td>\n</tr>\n<tr>\n<td>Initial Deposit</td>\n<td class=\"text-right\">$500.00</td>\n</tr>\n<tr>\n<td>Total Interest Accrued by Tax Collector Pursuant to Section 197.542 F.S.</td>\n<td class=\"text-right\">$117.28</td>\n</tr>\n<tr class=\"public-subtotals\">\n<td colspan=\"2\" class=\"text-right\">\n<span class=\"muted\">Amounts Certified by Tax Collector:</span>\n<strong>$7,936.10</strong>\n</td>\n</tr>\n<tr>\n<td class=\"public-sections\"><span class=\"text-normal\">Amount Certified by Clerk of Court</span></td>\n<td class=\"public-sections text-right\"><span class=\"text-normal\">Amount</span></td>\n</tr>\n<tr>\n<td>Additional Deposit</td>\n<td class=\"text-right\">$0.00</td>\n</tr>\n<tr>\n<td>Clerk of Court - Statutory Fee</td>\n<td class=\"text-right\">$60.00</td>\n</tr>\n<tr>\n<td>Clerk of Court - NOA Recording Fee</td>\n<td class=\"text-right\">$10.00</td>\n</tr>\n<tr>\n<td>Clerk of Court - Mailing Cost</td>\n<td class=\"text-right\">$134.40</td>\n</tr>\n<tr>\n<td>Electronic Auction Fee</td>\n<td class=\"text-right\">$95.00</td>\n</tr>\n<tr>\n<td>Gannett Florida LocaliQ</td>\n<td class=\"text-right\">$35.00</td>\n</tr>\n<tr>\n<td>Sarasota County Sheriff</td>\n<td class=\"text-right\">$40.00</td>\n</tr>\n<tr>\n<td>Interest Computed by Clerk of Court Pursuant to Section 197.542 F.S</td>\n<td class=\"text-right\">$351.85</td>\n</tr>\n<tr class=\"public-subtotals\">\n<td colspan=\"2\" class=\"text-right\">\n<span class=\"muted\">Amount Certified by Clerk of Court:</span>\n<strong>$726.25</strong>\n</td>\n</tr>\n<tr>\n<td class=\"public-sections\"><span class=\"text-normal\">Additional Amounts Subtotal</span></td>\n<td class=\"public-sections text-right\"><span class=\"text-normal\">Amount</span></td>\n</tr>\n<tr>\n<td>One Half Assessed Value Homestead pursuant s. 197.502 F.S.</td>\n<td class=\"text-right\">$0.00</td>\n</tr>\n<tr>\n<td>Additional Delinquent Taxes</td>\n<td class=\"text-right\">$0.00</td>\n</tr>\n<tr class=\"public-subtotals\">\n<td colspan=\"2\" class=\"text-right\">\n<span class=\"muted\">Additional Amounts Subtotal:</span>\n<strong>$0.00</strong>\n</td>\n</tr>\n<tr>\n<td>Statutory (Opening) Bid</td>\n<td class=\"text-right\">$8,287.95</td>\n</tr>\n<tr>\n<td>Redemption Fee</td>\n<td class=\"text-right\">$6.25</td>\n</tr>\n<tr>\n<td>Bidder Deposit (Defaulted)</td>\n<td class=\"text-right\">$0.00</td>\n</tr>\n<tr>\n<td>Bidder Deposit (Resale Fees)</td>\n<td class=\"text-right\">$0.00</td>\n</tr>\n<tr>\n<td>Redemption Interest Amount</td>\n<td class=\"text-right\">$351.85</td>\n</tr>\n<tr>\n<td>Redemption Amount</td>\n<td class=\"text-right\">$8,294.20</td>\n</tr>\n<tr>\n<td>Bidder Deposit (Funds)</td>\n<td class=\"text-right\">$0.00</td>\n</tr>\n<tr>\n<td colspan=\"2\" class=\"public-subtitles\">Surplus Case Fees</td>\n</tr>\n<tr>\n<td class=\"public-sections\"><span class=\"text-normal\">Surplus</span></td>\n<td class=\"public-sections text-right\"><span class=\"text-normal\">Amount</span></td>\n</tr>\n<tr>\n<td>Overbid Fee - 3%</td>\n<td class=\"text-right\">$15.00</td>\n</tr>\n<tr>\n<td>Overbid Fee - 1.5%</td>\n<td class=\"text-right\">$661.53</td>\n</tr>\n<tr>\n<td>Clerk of Court - Surplus Mailing</td>\n<td class=\"text-right\">$9.62</td>\n</tr>\n<tr>\n<td>Surplus Fee</td>\n<td class=\"text-right\">$10.00</td>\n</tr>\n<tr class=\"public-subtotals\">\n<td colspan=\"2\" class=\"text-right\">\n<span class=\"muted\">Subtotal:</span>\n<strong>$696.15</strong>\n</td>\n</tr>\n<tr>\n<td colspan=\"2\" class=\"public-subtitles\">Post Auction Case Fees</td>\n</tr>\n<tr>\n<td class=\"public-sections\"><span class=\"text-normal\">Post Auction</span></td>\n<td class=\"public-sections text-right\"><span class=\"text-normal\">Amount</span></td>\n</tr>\n<tr>\n<td>Tax Deed Recording Fee</td>\n<td class=\"text-right\">$28.50</td>\n</tr>\n<tr>\n<td>Doc Stamps</td>\n<td class=\"text-right\">$370.30</td>\n</tr>\n<tr>\n<td>Registry Fee - 3%</td>\n<td class=\"text-right\">$0.00</td>\n</tr>\n<tr>\n<td>Registry Fee - 1.5%</td>\n<td class=\"text-right\">$0.00</td>\n</tr>\n<tr>\n<td>Winning Bid</td>\n<td class=\"text-right\">$52,900.00</td>\n</tr>\n<tr>\n<td>Winning Deposit</td>\n<td class=\"text-right\">$2,645.00</td>\n</tr>\n<tr>\n<td>R4C Opening Bid</td>\n<td class=\"text-right\">$8,287.95</td>\n</tr>\n<tr>\n<td>Affidavit Fee</td>\n<td class=\"text-right\">$0.00</td>\n</tr>\n<tr class=\"public-subtotals\">\n<td colspan=\"2\" class=\"text-right\">\n<span class=\"muted\">Subtotal:</span>\n<strong>$64,231.75</strong>\n</td>\n</tr>\n<tr>\n<td colspan=\"2\" class=\"public-subtitles\">Purchase from LAT</td>\n</tr>\n<tr>\n<td class=\"public-sections\"><span class=\"text-normal\">Purchase from LAT Sub Total</span></td>\n<td class=\"public-sections text-right\"><span class=\"text-normal\">Amount</span></td>\n</tr>\n<tr>\n<td>Purchase from LAT</td>\n<td class=\"text-right\">$0.00</td>\n</tr>\n<tr>\n<td>Purchase from LAT RECFEE</td>\n<td class=\"text-right\">$0.00</td>\n</tr>\n<tr>\n<td>Purchase from LAT POPFEE</td>\n<td class=\"text-right\">$0.00</td>\n</tr>\n<tr>\n<td>Purchase from LAT DOCSTAMPS</td>\n<td class=\"text-right\">$0.00</td>\n</tr>\n<tr class=\"public-subtotals\">\n<td colspan=\"2\" class=\"text-right\">\n<span class=\"muted\">Subtotal:</span>\n<strong>$0.00</strong>\n</td>\n</tr>\n</table>\n"
          },
          "redirectURL": "",
          "headersSize": -1,
          "bodySize": -1,
          "_transferSize": 5915,
          "_error": null,
          "_fetchedViaServiceWorker": false
        },
        "serverIPAddress": "52.0.11.115",
        "startedDateTime": "2025-12-08T10:00:37.806Z",
        "time": 176.42000000341795,
        "timings": {
          "blocked": 1.2110000227484852,
          "dns": -1,
          "ssl": -1,
          "connect": -1,
          "send": 0.39,
          "wait": 173.51600001249463,
          "receive": 1.302999968174845,
          "_blocked_queueing": 0.6260000227484852,
          "_workerStart": -1,
          "_workerReady": -1,
          "_workerFetchStart": -1,
          "_workerRespondWithSettled": -1
        }
      },
      {
        "_connectionId": "807921",
        "_initiator": {
          "type": "script",
          "stack": {
            "callFrames": [
              {
                "functionName": "send",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 25631
              },
              {
                "functionName": "ajax",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 21519
              },
              {
                "functionName": "m.fn.load",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 3,
                "columnNumber": 28478
              },
              {
                "functionName": "toggleTabs",
                "scriptId": "3760",
                "url": "https://sarasota.realtdm.com/includes/javascript/public/public.js?v=1.0.68.001",
                "lineNumber": 86,
                "columnNumber": 10
              },
              {
                "functionName": "",
                "scriptId": "3760",
                "url": "https://sarasota.realtdm.com/includes/javascript/public/public.js?v=1.0.68.001",
                "lineNumber": 71,
                "columnNumber": 2
              },
              {
                "functionName": "dispatch",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
                "lineNumber": 2,
                "columnNumber": 8548
              },
              {
                "functionName": "r.handle",
                "scriptId": "3764",
                "url": "https://sarasota.realtdm.com/includes/javascript/jquery.js",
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
        "pageref": "page_11",
        "request": {
          "method": "POST",
          "url": "https://sarasota.realtdm.com/public/cases/dspCaseDocuments",
          "httpVersion": "http/2.0",
          "headers": [
            {
              "name": ":authority",
              "value": "sarasota.realtdm.com"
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
              "value": "cfid=46bfdad8-b98d-4d44-98a4-9a6a8023e89e; cftoken=0; JSESSIONID=5EA1B33662AC316264C781B8826791B2; AWSALB=dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2; AWSALBCORS=dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2"
            },
            {
              "name": "dnt",
              "value": "1"
            },
            {
              "name": "origin",
              "value": "https://sarasota.realtdm.com"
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
              "value": "https://sarasota.realtdm.com/public/cases/details"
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
              "value": "46bfdad8-b98d-4d44-98a4-9a6a8023e89e",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2027-01-12T09:56:46.148Z",
              "httpOnly": true,
              "secure": false
            },
            {
              "name": "cftoken",
              "value": "0",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2027-01-12T09:56:46.148Z",
              "httpOnly": true,
              "secure": false
            },
            {
              "name": "JSESSIONID",
              "value": "5EA1B33662AC316264C781B8826791B2",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "1969-12-31T23:59:59.000Z",
              "httpOnly": true,
              "secure": true
            },
            {
              "name": "AWSALB",
              "value": "dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2025-12-15T09:59:15.100Z",
              "httpOnly": false,
              "secure": false
            },
            {
              "name": "AWSALBCORS",
              "value": "dyqipJuRmQ2L7kZExPrU0VxoanHnNF0fFEV+Mlg9qoWyiJ9MqcXli4ozT5glA89tlC5hx0UYuJ+j/mcJ07Cx6ox0kcfk2Qt1R8l7Ruxj1NIaSuMIWbvkb9vKUYL2",
              "path": "/",
              "domain": "sarasota.realtdm.com",
              "expires": "2025-12-15T09:59:15.100Z",
              "httpOnly": false,
              "secure": true,
              "sameSite": "None"
            }
          ],
          "headersSize": -1,
          "bodySize": 31,
          "postData": {
            "mimeType": "application/x-www-form-urlencoded; charset=UTF-8",
            "text": "caseID=82654&pageNum=1&control=",
            "params": [
              {
                "name": "caseID",
                "value": "82654"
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
              "value": "8875"
            },
            {
              "name": "content-type",
              "value": "text/html;charset=UTF-8"
            },
            {
              "name": "date",
              "value": "Mon, 08 Dec 2025 10:00:39 GMT"
            },
            {
              "name": "server",
              "value": "Apache-Coyote/1.1"
            }
          ],
          "cookies": [],
          "content": {
            "size": 8875,
            "mimeType": "text/html",
            "text": "<div class=\"public-titles\">\n<div class=\"public-pagination\">\n<span class=\"muted text-small\">Found 48 records on 3 pages</span>\n<div class=\"btn-group\">\n<a href=\"javascript:void(0)\" class=\"btn dropdown-toggle\" data-toggle=\"dropdown\">\nPage 1 of 3\n<span class=\"caret\"></span>\n</a>\n<ul class=\"dropdown-menu text-left\">\n<li><a href=\"javascript:void(0)\" class=\"public-pagination-page\" data-pagenumber=\"1\"><strong>Page 1</strong> of 3</a></li>\n<li><a href=\"javascript:void(0)\" class=\"public-pagination-page\" data-pagenumber=\"2\"><strong>Page 2</strong> of 3</a></li>\n<li><a href=\"javascript:void(0)\" class=\"public-pagination-page\" data-pagenumber=\"3\"><strong>Page 3</strong> of 3</a></li>\n</ul>\n</div>\n</div>\n<h1>Case Documents</h1>\n</div>\n<table class=\"table table-public\">\n<thead>\n<th width=\"10\"></th>\n<th>Document</th>\n<th width=\"300\">Details</th>\n<th width=\"100\" class=\"text-right\">Upload Date</th>\n<th width=\"50\" class=\"text-center\">View</th>\n</thead>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>RFLR - Additional Claims - Sarasota County Board of County Commissioners</strong>\n<div class=\"text-small muted\">25-0291 - RFLR - Additional Claims.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">November 4, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10060433\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>Surplus/Claims Document - Sarasota County Board of County Commissioners</strong>\n<div class=\"text-small muted\">2025TD0002910002.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">November 4, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10056507\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>Surplus/Claims Document - Sarasota County Board of County Commissioners</strong>\n<div class=\"text-small muted\">2025 TD 0002910003.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">November 4, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10056390\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>Publication Invoice</strong>\n<div class=\"text-small muted\">Publication Invoice.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">November 3, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10052881\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>RFLR - Government Lienholder</strong>\n<div class=\"text-small muted\">25-0291 - RFLR - Government Lienholder.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">October 31, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10039095\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>Recorded Deed</strong>\n<div class=\"text-small muted\">2025TD0002910001.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">October 31, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10039058\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>Recorded Proof of Publication</strong>\n<div class=\"text-small muted\">2025TD000291.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">October 30, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10033499\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>SURPLUS_LETTER</strong>\n<div class=\"text-small muted\">SURPLUS_LETTER.pdf</div>\n</td>\n<td>The Surplus Letter is now available</td>\n<td class=\"text-right\" width=\"150\">October 29, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10023888\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>Bid Log</strong>\n<div class=\"text-small muted\">2025_TD_000291.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">October 28, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10022031\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>USPS Certified Mail Status</strong>\n<div class=\"text-small muted\">SARASOTA COUNTY.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">October 27, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10005681\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>USPS Certified Mail Status</strong>\n<div class=\"text-small muted\">FISCHVOGT TAMMY.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">October 27, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10005680\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>USPS Certified Mail Status</strong>\n<div class=\"text-small muted\">FISCHVOGT TAMMY W.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">October 27, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10005679\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>USPS Certified Mail Status</strong>\n<div class=\"text-small muted\">FISCHVOGT TAMMY W..pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">October 27, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10005678\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>USPS Certified Mail Status</strong>\n<div class=\"text-small muted\">ELEVENTH TALENT, LLC.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">October 27, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10005677\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>USPS Certified Mail Status</strong>\n<div class=\"text-small muted\">CROOKER CHERYL.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">October 27, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10005676\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>USPS Certified Mail Status</strong>\n<div class=\"text-small muted\">CROOKER CHERYL W..pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">October 27, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10005675\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>USPS Certified Mail Status</strong>\n<div class=\"text-small muted\">BLOOMFIELD-JEWELL LINDA taxys.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">October 27, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10005674\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>USPS Certified Mail Status</strong>\n<div class=\"text-small muted\">BLOOMFIELD-COMBS SANDRA K taxys.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">October 27, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10005673\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>USPS Certified Mail Status</strong>\n<div class=\"text-small muted\">BLOOMFIELD WILLIAM A.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">October 27, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10005672\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n<tr>\n<td><i class=\"icon icon-file icon-dim\"></i></td>\n<td>\n<strong>USPS Certified Mail Status</strong>\n<div class=\"text-small muted\">BLOOMFIELD VERNON M.pdf</div>\n</td>\n<td>Case Document Uploaded</td>\n<td class=\"text-right\" width=\"150\">October 27, 2025</td>\n<td class=\"text-center\">\n<button class=\"btn btn-small\" data-documentid=\"10005671\" data-doctype=\"CASE_LOG\">View</button>\n</td>\n</tr>\n</table>\n"
          },
          "redirectURL": "",
          "headersSize": -1,
          "bodySize": -1,
          "_transferSize": 8981,
          "_error": null,
          "_fetchedViaServiceWorker": false
        },
        "serverIPAddress": "52.0.11.115",
        "startedDateTime": "2025-12-08T10:00:39.355Z",
        "time": 167.3059999884572,
        "timings": {
          "blocked": 1.4240000097174197,
          "dns": -1,
          "ssl": -1,
          "connect": -1,
          "send": 0.44999999999999996,
          "wait": 164.07500000683592,
          "receive": 1.3569999719038606,
          "_blocked_queueing": 0.6090000097174197,
          "_workerStart": -1,
          "_workerReady": -1,
          "_workerFetchStart": -1,
          "_workerRespondWithSettled": -1
        }
      }
    ]
  }
}