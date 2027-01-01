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

Day 04 — Mon, Dec 21, 2026
• Built: Nested Django templates (students/templates/students/base.html, list.html, detail.html) with render() HTML views (student_page_list, student_page_detail) and pages/ routes, a Python OOP OopPrep serialization class (__init__, __str__, to_dict, deactivate), an O(n) Java HashMap TwoSum solution with duplicate/self-match guards, and a PostgreSQL orders aggregation query (WHERE, GROUP BY, HAVING, ORDER BY).
• Learned: Django Template Language (DTL) inheritance ({% extends %}, {% block %}), reverse URL tags ({% url %}), context variables ({{ ... }}) vs. logic tags ({% ... %}), Python class design preparing for Django Models, PostgreSQL GROUP BY and single-quote string rules, and Physical Layer (OSI Layer 1) transmission media (Cat5e/Cat6 twisted pair, Fiber optics, Wi-Fi 802.11), bit rate vs. latency, attenuation, interference, and live IPv6 gateway ping -6 jitter diagnosis.

Day 05 — Tue, Dec 22, 2026
• Built: Django StudentForm (students/forms.py) with built-in field constraints (CharField, EmailField) and custom clean_email() / clean_name() validation, register.html with {% csrf_token %} and {{ form.as_p }}, student_register view (GET/POST handling + redirect) and pages/register/ route, plus an O(n) Java HashMap DistinctAbsolute (Contains Duplicate II) solution and a PostgreSQL departments–employees LEFT JOIN + DECIMAL(10, 2) aggregation query.
• Learned: Django's 3-stage form.is_valid() pipeline, frontend HTML5 vs. backend Python validation security, CsrfViewMiddleware token/cookie verification (403 Forbidden), resolving views.py ↔ forms.py circular imports and UnboundLocalError, and Computer Networking ports, sockets, 127.0.0.1 loopback vs. 0.0.0.0 wildcard binding, well-known/registered/ephemeral port ranges, and Windows netstat -ano + tasklist PID inspection.


Day 06 — Wed, Dec 23, 2026
• Built: Complete Student Management System Part 1 (Full CRUD) by adding StudentForm.__init__ with super() and student_id tracking, student_edit view (initial=student pre-fill + update validation), edit.html template, POST-only CSRF-protected student_delete view (405 Method Not Allowed on GET) with detail.html action controls, plus an O(n) Java sliding window MaxSubSum solution and a PostgreSQL courses–enrollments LEFT JOIN + DECIMAL(10, 2) + HAVING revenue query.
• Learned: Python OOP inheritance with __init__ and super().__init__(*args, **kwargs), why GET requests must never mutate data, why SQL HAVING executes before SELECT (requiring full aggregate expressions instead of aliases), Computer Networking Module 1 end-to-end packet flow (Browser → OS Socket → Middleware → URLs → View), Cat6 (100m full-duplex) vs. Wi-Fi (802.11 half-duplex jitter), and live testing runserver 0.0.0.0:8000 vs. 127.0.0.1:8000.

Day 07 — Thu, Dec 24, 2026
• Built: Django Department, Course, and Student models (students/models.py) with ForeignKey relationships (CASCADE & SET_NULL), related_name reverse lookups, and __str__ representations, generated and applied migrations (0001_initial & 0002), verified ORM queries (get_or_create, filter, exclude, get, qs.query) in manage.py shell, plus an O(N * K) Java LinkedHashMap GroupAnagrams solution and a PostgreSQL multi-LEFT JOIN COUNT(DISTINCT) department summary query.
• Learned: Django ORM lazy QuerySet evaluation vs. immediate execution, how django_migrations tracks applied schemas, why python manage.py shell requires restarting to reload updated model methods, Computer Networking Layer 2 48-bit MAC structure (24-bit OUI + 24-bit NIC), Broadcast MAC (FF-FF-FF-FF-FF-FF), Ethernet II frame fields (EtherType 0x0800/0x0806 & 1500-byte MTU), CRC-32 error detection, and inspecting physical MAC addresses with ipconfig /all.

Day 08 — Sat, Dec 26, 2026
• Built: Upgraded Student model with course ForeignKey and marks field (migration 0003), seeded database records via get_or_create and update_or_create in manage.py shell, verified 8 ORM queries (field lookups, Q objects OR/AND/NOT, order_by, LIMIT slicing, values, values_list), and upgraded student_list view + template with live ?q= search, ?sort= whitelisted ordering, select_related, aggregate() summary, and Course.objects.annotate() stats.
• Learned: Differences between get_or_create vs. update_or_create, values() vs. values_list(flat=True), why SQL LIMIT forbids negative QuerySet indexing, why views bundle multiple queries for template rendering, Computer Networking ARP Request (Broadcast) vs. Reply (Unicast), ARP cache poisoning (stateless MitM vulnerability), Switch MAC table learning (Source MAC) vs. flooding (unknown Destination MAC), and inspecting dynamic vs. static entries with arp -a.


Day 10 - Mon, Dec 28, 2026
• Built: Implemented and queried Django model relationships (OneToOneField, ForeignKey, and ManyToManyField) connecting students to profiles, departments, and courses, verified forward and reverse relations (related_name, .add(), .remove(), .set()) in manage.py shell, and designed multi-tier cloud VPC subnet ranges (Public Web /24, Private App /24, Private DB /28).
• Learned: Choosing Django relationship types based on real-world data cardinality (1:1, N:1, M:N), how ManyToManyField creates a SQL junction table, forward vs. reverse ORM traversal (related_name vs. _set), select_related vs. prefetch_related optimization, IPv4 header fields (TTL, Protocol 1/6/17), RFC 1918 Private IP ranges, CIDR usable host calculation (2^h - 2), and multi-tier cloud subnet isolation.

Day 11 - Tue, Dec 29, 2026
• Built: Benchmarked and eliminated N+1 queries in Django (reducing 17 SQL queries down to 2 using select_related and prefetch_related), verified live view query counts with CaptureQueriesContext, upgraded index.html with skill pill badges and profile bio, registered Skill in admin.py, solved Longest Substring Without Repeating Characters in Java (O(N) Sliding Window), and wrote SQL LEFT JOIN anti-join queries.
• Learned: Django QuerySet lazy evaluation, how select_related (SQL JOIN) differs from prefetch_related (WHERE IN batch query + Python join), avoiding expensive allocations/queries inside loops, OS ephemeral ports vs. Static NAT, Dynamic NAT, and PAT (NAT Overload) for sharing 1 public IP across outbound Django API calls.

Day 12 - Wed, Dec 30, 2026 (Week 2 Completion)
• Built: Added PostgreSQL CheckConstraint (0-100 marks) via migration 0004, wrote and verified 15 independent Django ORM queries, built the Student Management System /reports/ dashboard (executing in 3 SQL queries via CaptureQueriesContext), solved Container With Most Water in Java (O(N) Two Pointers), and wrote SQL scalar and multi-row IN subqueries.
• Learned: Database-level CheckConstraints, distinct related_name rules for multiple ForeignKeys to the same model, explaining select_related (SQL JOIN) vs. prefetch_related (WHERE IN + Python join), SQL subqueries from scratch, and IPv6 concepts (128-bit hex addressing, ::1 loopback, SLAAC, why IPv6 eliminates NAT while keeping stateful firewalls, and Dual-Stack servers).

Day 13 - Thu, Dec 31, 2026
• Built: Implemented Django session-based authentication (register, login, and POST-only logout views), protected all student directory, CRUD, and report routes with @login_required, separated student_form.html from register.html, created and tested Admin and Student accounts, solved Minimum Size Subarray Sum in Java (O(N) variable sliding window), wrote a PostgreSQL DENSE_RANK() CTE to filter the top 2 students per department, and inspected the live IPv4 routing table via route print -4.
• Learned: How Django authentication works end-to-end (pbkdf2_sha256 salted password hashing, django_session storing _auth_user_id, sessionid cookie verification via middleware attaching request.user), why custom user models must be defined before the first migration, CSRF protection on POST logouts, SQL window functions (ROW_NUMBER, RANK, DENSE_RANK with OVER PARTITION BY), and IP routing concepts (hop-by-hop forwarding, Longest Prefix Match, Default Gateway 0.0.0.0/0, and routing metrics).

Day 14 - Fri, Jan 1, 2027
• Built: Implemented Role-Based Access Control (RBAC) in Django using Admin and Student groups, automated default Student group assignment upon registration via Group.objects.get_or_create(), built role-based login redirects, restricted admin-dashboard and student-dashboard views with @login_required and PermissionDenied (403 Forbidden), solved Fruit Into Baskets (LeetCode #904) in Java using an O(N) sliding window with last-seen index tracking, and wrote a PostgreSQL DENSE_RANK() CTE to query the 2nd highest distinct marks per department.
• Learned: The difference between Authentication ("who are you?" -> 302 login redirect) and Authorization ("what are you allowed to do?" -> 403 Forbidden), how Django's auth_group and auth_user_groups Many-to-Many bridge tables enforce RBAC, why public sign-ups follow the Principle of Least Privilege, how to evict the earliest last-seen element in a sliding window using Collections.min(map.values()), and how Static vs. Dynamic routing protocols (RIP hop count, OSPF Dijkstra/bandwidth, BGP AS-path) and Cloud VPC route tables (10.0.0.0/16 local vs. 0.0.0.0/0 IGW/NAT Gateway) direct network traffic.
