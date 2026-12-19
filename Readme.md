# student_management_system


Day 01 — Thu, Dec 17, 2026
Built: Django project skeleton (config/ + core/ app) with a working /api/status/ JsonResponse endpoint, plus optimized Java Sliding Window (O(n)) and PostgreSQL-ready LEFT JOIN + COALESCE queries.
Learned: Django MVT & request-response lifecycle, HTTP methods/status codes (200, 400, 404), URL prefix routing, and end-to-end networking (DHCP DORA -> Switch/Router -> DNS -> TCP 3-Way Handshake -> TLS -> Stateless HTTP).

Day 02 — Fri, Dec 18, 2026
Built: Modular `students` app with `app_name = "students"` namespace and 5 dynamic routes (`list` with `?city=` query param, `create/`, `<int:student_id>`, `<str:dept_name>`, `<slug:profile_slug>`), plus `O(n)` / `O(1)` Java frequency-array string logic and SQL `HAVING` + `LEFT JOIN ... ON` queries.
Learned: Django regex path-converter compilation, route ordering (static before dynamic), `QueryDict` vs. path parameters, URL namespaces, and OSI 7-Layer vs. TCP/IP 4-Layer mapping, PDUs (Data -> Segment -> Packet -> Frame with FCS -> Bits), and encapsulation/hop-by-hop MAC vs. end-to-end IP routing.


Day 03 — Sat, Dec 19, 2026
Built: REST-style Function-Based Views (student_list, student_detail, student_create) with an in-memory STUDENTS_DB store, case-insensitive ?city= filtering, 404 ID lookup, @csrf_exempt POST JSON creation with 400/405 validation, plus O(n) / O(1) Java prefix-suffix ProductExceptSelf and PostgreSQL LEFT JOIN + COALESCE + DECIMAL(10, 2) aggregation queries.
Learned: Django's WSGI/ASGI request handler vs. Middleware pipeline, HttpRequest attributes (request.GET vs. request.POST vs. request.body raw bytes), json.loads() error handling, JsonResponse dict-wrapping, Invoke-RestMethod API testing, and Network Scopes (Internet/Intranet/Extranet), Scales (LAN/MAN/WAN), Star vs. Mesh topologies, and Bandwidth vs. Latency.