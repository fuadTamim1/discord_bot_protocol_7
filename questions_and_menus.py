# questions.py

ALL_QUESTIONS = {
    # --- 🟢 EASY TIER (1 POINT) - 50 Questions ---
    "E1":  {"tier": "easy", "q": " What is the standard file extension for a Python script?", "ans": ["py", ".py"], "pts": 1},
    "E2":  {"tier": "easy", "q": " What is the C++ standard output stream used to print text?", "ans": ["cout", "std::cout"], "pts": 1},
    "E3":  {"tier": "easy", "q": " Which computer component is 'Volatile Memory' (loses data when power is off)?", "ans": ["ram", "random access memory"], "pts": 1},
    "E4":  {"tier": "easy", "q": " What is the standard markup language used to structure web pages?", "ans": ["html", "html 5"], "pts": 1},
    "E5":  {"tier": "easy", "q": " What is the primary Python library used to interact with the Discord API?", "ans": ["discord.py"], "pts": 1},
    "E6":  {"tier": "easy", "q": " Which popular mobile Operating System is based on the Linux Kernel?", "ans": ["android"], "pts": 1},
    "E7":  {"tier": "easy", "q": " What command lists directory contents in a Linux terminal?", "ans": ["ls"], "pts": 1},
    "E8":  {"tier": "easy", "q": " What famous 3-letter term for a software error comes from a real moth?", "ans": ["bug"], "pts": 1},
    "E9":  {"tier": "easy", "q": " Computers use a number system with only 0s and 1s. What is it called?", "ans": ["binary", "base 2"], "pts": 1},
    "E10": {"tier": "easy", "q": " What common connector standard replaced serial/parallel ports?", "ans": ["usb", "universal serial bus"], "pts": 1},
    "E11": {"tier": "easy", "q": " What does CPU stand for?", "ans": ["central processing unit"], "pts": 1},
    "E12": {"tier": "easy", "q": " What does GPU stand for?", "ans": ["graphics processing unit"], "pts": 1},
    "E13": {"tier": "easy", "q": " What does HTTP stand for?", "ans": ["hypertext transfer protocol"], "pts": 1},
    "E14": {"tier": "easy", "q": " What programming language is known as the 'language of the web' alongside HTML and CSS?", "ans": ["javascript", "js"], "pts": 1},
    "E15": {"tier": "easy", "q": " What is the HTTP Error Code for 'Not Found'?", "ans": ["404"], "pts": 1},
    "E16": {"tier": "easy", "q": " What network term describes a set of rules for formatting and processing data?", "ans": ["protocol"], "pts": 1},
    "E17": {"tier": "easy", "q": " What is the smallest unit of data in a computer?", "ans": ["bit"], "pts": 1},
    "E18": {"tier": "easy", "q": " How many bits are in a standard byte?", "ans": ["8", "eight"], "pts": 1},
    "E19": {"tier": "easy", "q": " In Python, what keyword is used to define a function?", "ans": ["def"], "pts": 1},
    "E20": {"tier": "easy", "q": " What does GUI stand for?", "ans": ["graphical user interface"], "pts": 1},
    "E21": {"tier": "easy", "q": " What command checks the network connection to another server?", "ans": ["ping"], "pts": 1},
    "E22": {"tier": "easy", "q": " What does OS stand for?", "ans": ["operating system"], "pts": 1},
    "E23": {"tier": "easy", "q": " In HTML, what tag is used to create a hyperlink?", "ans": ["a", "<a>"], "pts": 1},
    "E24": {"tier": "easy", "q": " What data type represents True or False?", "ans": ["boolean", "bool"], "pts": 1},
    "E25": {"tier": "easy", "q": " What kind of software translates human-readable code into machine code?", "ans": ["compiler"], "pts": 1},
    "E26": {"tier": "easy", "q": " What Linux command prints the current working directory?", "ans": ["pwd"], "pts": 1},
    "E27": {"tier": "easy", "q": " What does IP stand for in networking?", "ans": ["internet protocol"], "pts": 1},
    "E28": {"tier": "easy", "q": " What CSS property controls the text size of an element?", "ans": ["font-size"], "pts": 1},
    "E29": {"tier": "easy", "q": " What Python data structure uses key-value pairs?", "ans": ["dictionary", "dict"], "pts": 1},
    "E30": {"tier": "easy", "q": " What symbol starts a single-line comment in C++?", "ans": ["//"], "pts": 1},
    "E31": {"tier": "easy", "q": " What symbol starts a single-line comment in Python?", "ans": ["#", "hash", "pound"], "pts": 1},
    "E32": {"tier": "easy", "q": " What does LAN stand for?", "ans": ["local area network"], "pts": 1},
    "E33": {"tier": "easy", "q": " What is DNS short for?", "ans": ["domain name system"], "pts": 1},
    "E34": {"tier": "easy", "q": " In C++, what keyword is used to retrieve a value from a function?", "ans": ["return"], "pts": 1},
    "E35": {"tier": "easy", "q": " What does SSD stand for?", "ans": ["solid state drive"], "pts": 1},
    "E36": {"tier": "easy", "q": " What command line interface acts as the default shell for most Linux distributions?", "ans": ["bash"], "pts": 1},
    "E37": {"tier": "easy", "q": " What does URL stand for?", "ans": ["uniform resource locator"], "pts": 1},
    "E38": {"tier": "easy", "q": " What hardware device directs data traffic between different local networks?", "ans": ["router"], "pts": 1},
    "E39": {"tier": "easy", "q": " In JS, what keyword was traditionally used to declare a variable before 'let' and 'const'?", "ans": ["var"], "pts": 1},
    "E40": {"tier": "easy", "q": " What network security system monitors and controls incoming and outgoing traffic?", "ans": ["firewall"], "pts": 1},
    "E41": {"tier": "easy", "q": " What is the heart of a Linux operating system called?", "ans": ["kernel"], "pts": 1},
    "E42": {"tier": "easy", "q": " In Python, what function is used to output text to the console?", "ans": ["print", "print()"], "pts": 1},
    "E43": {"tier": "easy", "q": " What type of port is typically used to connect a monitor to a PC for high-def video and audio?", "ans": ["hdmi"], "pts": 1},
    "E44": {"tier": "easy", "q": " What is the term for a program that secretly monitors user activity?", "ans": ["spyware"], "pts": 1},
    "E45": {"tier": "easy", "q": " What symbol is used to assign a value to a variable in most programming languages?", "ans": ["=", "equals", "equal sign"], "pts": 1},
    "E46": {"tier": "easy", "q": " In a competitive programming contest, what does 'AC' typically stand for?", "ans": ["accepted"], "pts": 1},
    "E47": {"tier": "easy", "q": " What does ROM stand for?", "ans": ["read only memory"], "pts": 1},
    "E48": {"tier": "easy", "q": " What is the physical address assigned to a network interface controller (NIC) called?", "ans": ["mac address", "mac"], "pts": 1},
    "E49": {"tier": "easy", "q": " What key combination typically stops a running terminal process?", "ans": ["ctrl+c", "ctrl c", "ctrl + c"], "pts": 1},
    "E50": {"tier": "easy", "q": " What does API stand for?", "ans": ["application programming interface"], "pts": 1},

    # --- 🟡 MID TIER (2 POINTS) - 50 Questions ---
    "M1":  {"tier": "mid", "q": " In Linux, what background daemon schedules scripts to run automatically?", "ans": ["cron", "crond", "crontab"], "pts": 2},
    "M2":  {"tier": "mid", "q": " What C++ standard library template is used for dynamic arrays?", "ans": ["vector", "std::vector"], "pts": 2},
    "M3":  {"tier": "mid", "q": " What popular competitive programming platform is known for its Division 1/2/3/4 rating system?", "ans": ["codeforces"], "pts": 2},
    "M4":  {"tier": "mid", "q": " What C++ data structure stores key-value pairs in a sorted manner?", "ans": ["map", "std::map"], "pts": 2},
    "M5":  {"tier": "mid", "q": " What command changes file permissions in Linux?", "ans": ["chmod"], "pts": 2},
    "M6":  {"tier": "mid", "q": " Which networking Protocol securely logs you into a remote server?", "ans": ["ssh", "secure shell"], "pts": 2},
    "M7":  {"tier": "mid", "q": " What is the process of converting plaintext into unreadable ciphertext called?", "ans": ["encryption"], "pts": 2},
    "M8":  {"tier": "mid", "q": " In Object-Oriented Programming, what concept allows a child class to take on methods of a parent class?", "ans": ["inheritance"], "pts": 2},
    "M9":  {"tier": "mid", "q": " What network protocol dynamically assigns IP addresses to devices?", "ans": ["dhcp"], "pts": 2},
    "M10": {"tier": "mid", "q": " What does SQL stand for?", "ans": ["structured query language"], "pts": 2},
    "M11": {"tier": "mid", "q": " In Linux, what command gives you 'Superuser' (Admin) privileges?", "ans": ["sudo", "su"], "pts": 2},
    "M12": {"tier": "mid", "q": " What git command saves your changes to the local repository?", "ans": ["commit", "git commit"], "pts": 2},
    "M13": {"tier": "mid", "q": " What is the time complexity of a Binary Search? (Big O notation)", "ans": ["o(log n)", "log n"], "pts": 2},
    "M14": {"tier": "mid", "q": " What transport layer protocol provides reliable, ordered, and error-checked delivery of packets?", "ans": ["tcp", "transmission control protocol"], "pts": 2},
    "M15": {"tier": "mid", "q": " What transport layer protocol is connectionless and faster, but does not guarantee delivery?", "ans": ["udp", "user datagram protocol"], "pts": 2},
    "M16": {"tier": "mid", "q": " What technique allows a function to call itself?", "ans": ["recursion", "recursive"], "pts": 2},
    "M17": {"tier": "mid", "q": " In Python, what keyword allows a variable to be accessed and modified outside its local scope?", "ans": ["global"], "pts": 2},
    "M18": {"tier": "mid", "q": " In JS, what function attaches an event handler to an HTML element?", "ans": ["addeventlistener"], "pts": 2},
    "M19": {"tier": "mid", "q": " What C++ data type is specifically designed to store memory addresses?", "ans": ["pointer"], "pts": 2},
    "M20": {"tier": "mid", "q": " What type of attack floods a server with traffic to overwhelm it?", "ans": ["ddos", "dos"], "pts": 2},
    "M21": {"tier": "mid", "q": " In bash, what symbol pipes the output of one command into the input of another?", "ans": ["|", "pipe"], "pts": 2},
    "M22": {"tier": "mid", "q": " What data format is widely used for API responses and stands for JavaScript Object Notation?", "ans": ["json"], "pts": 2},
    "M23": {"tier": "mid", "q": " What is the 'Loopback' IP address used to ping your own machine?", "ans": ["127.0.0.1", "localhost"], "pts": 2},
    "M24": {"tier": "mid", "q": " In OOP, what concept restricts direct access to some of an object's components?", "ans": ["encapsulation"], "pts": 2},
    "M25": {"tier": "mid", "q": " What does BIOS stand for?", "ans": ["basic input output system"], "pts": 2},
    "M26": {"tier": "mid", "q": " What git command uploads local repository content to a remote repository?", "ans": ["push", "git push"], "pts": 2},
    "M27": {"tier": "mid", "q": " In Linux, what directory contains system configuration files?", "ans": ["/etc", "etc"], "pts": 2},
    "M28": {"tier": "mid", "q": " In networking, what Layer 4 port does the SSH protocol operate on by default?", "ans": ["22"], "pts": 2},
    "M29": {"tier": "mid", "q": " In C++, what is the process of defining multiple functions with the same name but different parameters?", "ans": ["function overloading", "overloading"], "pts": 2},
    "M30": {"tier": "mid", "q": " What C++ container provides a double-ended queue?", "ans": ["deque", "std::deque"], "pts": 2},
    "M31": {"tier": "mid", "q": " What Linux command displays the amount of disk space available on the file system?", "ans": ["df"], "pts": 2},
    "M32": {"tier": "mid", "q": " What does VPN stand for?", "ans": ["virtual private network"], "pts": 2},
    "M33": {"tier": "mid", "q": " In C++, what operator is used to allocate memory dynamically on the heap?", "ans": ["new"], "pts": 2},
    "M34": {"tier": "mid", "q": " In C++, what operator is used to deallocate dynamically allocated memory to prevent leaks?", "ans": ["delete"], "pts": 2},
    "M35": {"tier": "mid", "q": " What is the process of finding and resolving bugs in software code?", "ans": ["debugging"], "pts": 2},
    "M36": {"tier": "mid", "q": " What type of database uses tables, rows, and columns?", "ans": ["relational", "sql", "rdbms"], "pts": 2},
    "M37": {"tier": "mid", "q": " Which data structure operates on a First In, First Out (FIFO) basis?", "ans": ["queue"], "pts": 2},
    "M38": {"tier": "mid", "q": " What Linux command searches for a specific string of text within files?", "ans": ["grep"], "pts": 2},
    "M39": {"tier": "mid", "q": " What is the common term for a 64-bit CPU architecture?", "ans": ["x86_64", "amd64", "x64"], "pts": 2},
    "M40": {"tier": "mid", "q": " What networking command tracks the pathway taken by a packet on an IP network?", "ans": ["traceroute", "tracert"], "pts": 2},
    "M41": {"tier": "mid", "q": " In programming, what is a function that belongs to a class or object called?", "ans": ["method"], "pts": 2},
    "M42": {"tier": "mid", "q": " What does IDE stand for in software development?", "ans": ["integrated development environment"], "pts": 2},
    "M43": {"tier": "mid", "q": " What is the hardware component responsible for managing heat dissipation from the CPU?", "ans": ["heatsink", "cooler","fan", "cpu cooler", "aio", "radiator"], "pts": 2},
    "M44": {"tier": "mid", "q": " In Discord.py, what object represents the context in which a command is being invoked?", "ans": ["ctx"], "pts": 2},
    "M45": {"tier": "mid", "q": " In the OSI Model, which layer (Layer 3) handles IP addressing and routing?", "ans": ["network", "network layer"], "pts": 2},
    "M46": {"tier": "mid", "q": " What C++ feature allows you to define a function or class to operate with generic types?", "ans": ["templates", "template"], "pts": 2},
    "M47": {"tier": "mid", "q": " In Bash, what does the 'chmod 777' command do?", "ans": ["grants all permissions", "read write execute for everyone", "give all permissions","full access","rwxrwxrwx","full permissions"], "pts": 2},
    "M48": {"tier": "mid", "q": " What does SSL stand for?", "ans": ["secure sockets layer"], "pts": 2},
    "M49": {"tier": "mid", "q": " In a competitive programming problem, what does 'TLE' stand for?", "ans": ["time limit exceeded"], "pts": 2},
    "M50": {"tier": "mid", "q": " What bash command outputs the first few lines of a file?", "ans": ["head"], "pts": 2},

    # --- 🔴 HARD TIER (3 POINTS) - 50 Questions ---
    "H1":  {"tier": "hard", "q": " What is the average time complexity of the C++ `std::sort` algorithm?", "ans": ["o(n log n)", "n log n","nlogn"], "pts": 3},
    "H2":  {"tier": "hard", "q": " In C++11, what type of smart pointer retains exclusive ownership of an object?", "ans": ["unique_ptr", "std::unique_ptr"], "pts": 3},
    "H3":  {"tier": "hard", "q": " What algorithmic technique involves breaking a problem down into overlapping subproblems and storing the results in a table to avoid redundant calculations?", "ans": ["dynamic programming", "dp", "memoization"], "pts": 3},
    "H4":  {"tier": "hard", "q": " What Discord.py feature explicitly requires developers to opt-in via the Developer Portal to access message content?", "ans": ["intents", "privileged intents", "message content intent"], "pts": 3},
    "H5":  {"tier": "hard", "q": " What architectural pattern separates an application into three main logical components: Model, View, and Controller?", "ans": ["mvc"], "pts": 3},
    "H6":  {"tier": "hard", "q": " What HTTP response code indicates 'Too Many Requests' (Rate Limiting)?", "ans": ["429"], "pts": 3},
    "H7":  {"tier": "hard", "q": " What C++11 keyword is used to guarantee that the value of a function or variable is evaluated at compile-time rather than runtime?", "ans": ["constexpr"], "pts": 3},
    "H8":  {"tier": "hard", "q": " What OS condition occurs when two or more processes are unable to proceed because each is waiting for the other to release a resource?", "ans": ["deadlock"], "pts": 3},
    "H9":  {"tier": "hard", "q": " What graph algorithm finds the shortest path between nodes in a graph with non-negative edge weights?", "ans": ["dijkstra", "dijkstra's algorithm"], "pts": 3},
    "H10": {"tier": "hard", "q": " What physical optical phenomenon allows data signals to travel thousands of miles down a fiber optic core without leaking into the cladding?", "ans": ["total internal reflection", "tir", "internal reflection"], "pts": 3},
    "H11": {"tier": "hard", "q": " In computer architecture, what high-speed memory sits directly between the CPU and the Main Memory?", "ans": ["cache", "cache memory"], "pts": 3},
    "H12": {"tier": "hard", "q": " What cryptographic attack involves precomputing hashes for all possible passwords and storing them in a massive database for rapid lookups?", "ans": ["rainbow table", "rainbow tables"], "pts": 3},
    "H13": {"tier": "hard", "q": " What C++ keyword specifies that a virtual function in a derived class is meant to replace a base class function?", "ans": ["override"], "pts": 3},
    "H14": {"tier": "hard", "q": " What sync mechanism allows only a specific number of threads to access a resource concurrently?", "ans": ["semaphore"], "pts": 3},
    "H15": {"tier": "hard", "q": " In Discord.py, what is the architectural framework used to organize a bot's commands and listeners into separate classes/files?", "ans": ["cogs", "cog"], "pts": 3},
    "H16": {"tier": "hard", "q": " What network protocol translates IP addresses into MAC addresses?", "ans": ["arp", "address resolution protocol"], "pts": 3},
    "H17": {"tier": "hard", "q": " What is the worst-case time complexity of the QuickSort algorithm?", "ans": ["o(n^2)", "o(n*n)","n*n","n^2"], "pts": 3},
    "H18": {"tier": "hard", "q": " What hardware component is responsible for virtual memory management and translating virtual addresses to physical ones?", "ans": ["mmu", "memory management unit"], "pts": 3},
    "H19": {"tier": "hard", "q": " What type of attack forces an end user to execute unwanted actions on a web application in which they're currently authenticated?", "ans": ["csrf", "cross-site request forgery"], "pts": 3},
    "H20": {"tier": "hard", "q": " What Linux command displays the current active running processes (similar to Task Manager)?", "ans": ["top", "htop"], "pts": 3},
    "H21": {"tier": "hard", "q": " What data structure does a Breadth-First Search (BFS) algorithm typically utilize?", "ans": ["queue"], "pts": 3},
    "H22": {"tier": "hard", "q": " What data structure does a Depth-First Search (DFS) algorithm typically utilize?", "ans": ["stack"], "pts": 3},
    "H23": {"tier": "hard", "q": " What is the term for a CPU executing multiple instruction streams simultaneously by sharing execution resources?", "ans": ["hyperthreading", "smt", "simultaneous multithreading"], "pts": 3},
    "H24": {"tier": "hard", "q": " In C++, what hidden pointer is passed to non-static member functions, pointing to the object invoking the function?", "ans": ["this", "this pointer"], "pts": 3},
    "H25": {"tier": "hard", "q": " What routing protocol is the fundamental routing protocol of the internet, exchanging routing info between autonomous systems?", "ans": ["bgp", "border gateway protocol"], "pts": 3},
    "H26": {"tier": "hard", "q": " In Linux process management, what specific signal instantly terminates a process with extreme prejudice, bypassing any cleanup handlers (Signal 9)?", "ans": ["sigkill", "kill -9"], "pts": 3},
    "H27": {"tier": "hard", "q": " What component of a compiler analyzes the sequence of tokens to determine their grammatical structure?", "ans": ["parser", "syntax analyzer"], "pts": 3},
    "H28": {"tier": "hard", "q": " What memory management technique involves moving inactive pages from RAM to a designated space on the hard drive?", "ans": ["paging", "swapping"], "pts": 3},
    "H29": {"tier": "hard", "q": " What web vulnerability allows an attacker to inject malicious scripts into trusted websites?", "ans": ["xss", "cross site scripting"], "pts": 3},
    "H30": {"tier": "hard", "q": " In Linux, what is the specific term for a process that has finished executing but remains in the process table because its parent hasn't read its exit status?", "ans": ["zombie", "zombie process", "defunct process"], "pts": 3},
    "H31": {"tier": "hard", "q": " What is the process of saving the state of a CPU so that its execution can be resumed later?", "ans": ["context switch", "context switching"], "pts": 3},
    "H32": {"tier": "hard", "q": " What Python module is commonly used to schedule asynchronous tasks, essential for Discord bots?", "ans": ["asyncio"], "pts": 3},
    "H33": {"tier": "hard", "q": " What Discord.py decorator is used to listen to socket events like 'on_message' or 'on_member_join'?", "ans": ["@bot.event", "bot.event"], "pts": 3},
    "H34": {"tier": "hard", "q": " What algorithm calculates the minimum spanning tree of a graph by selecting the cheapest unvisited edge?", "ans": ["kruskal", "prim", "kruskal's", "prim's"], "pts": 3},
    "H35": {"tier": "hard", "q": " What CPU architecture executes instructions based on a Complex Instruction Set Computer design?", "ans": ["cisc"], "pts": 3},
    "H36": {"tier": "hard", "q": " What is the standard port number for HTTPS traffic?", "ans": ["443"], "pts": 3},
    "H37": {"tier": "hard", "q": " What hardware cache stores recent translations of virtual memory to physical memory addresses?", "ans": ["tlb", "translation lookaside buffer"], "pts": 3},
    "H38": {"tier": "hard", "q": " What fatal OS-level error occurs when a program attempts to access a memory location that it is not allowed to access, often caused by dereferencing a null pointer?", "ans": ["segmentation fault", "segfault"], "pts": 3},
    "H39": {"tier": "hard", "q": " What is the term for a state where a system spends more time paging than executing instructions?", "ans": ["thrashing"], "pts": 3},
    "H40": {"tier": "hard", "q": " What hashing algorithm was famously deprecated due to collision vulnerabilities but is still widely referenced? (Outputs 128-bit hash)", "ans": ["md5"], "pts": 3},
    "H41": {"tier": "hard", "q": " What tree data structure keeps its height minimal to ensure O(log n) operations, utilizing tree rotations?", "ans": ["avl tree", "red-black tree", "red black tree"], "pts": 3},
    "H42": {"tier": "hard", "q": " What Linux file contains the hashed passwords of user accounts?", "ans": ["/etc/shadow","shadow"], "pts": 3},
    "H43": {"tier": "hard", "q": " What CPU feature attempts to guess the outcome of a conditional operation to maintain instruction pipeline flow?", "ans": ["branch prediction"], "pts": 3},
    "H44": {"tier": "hard", "q": " In Web Dev, what concept prevents a web page from making requests to a different domain than the one that served it?", "ans": ["cors", "cross-origin resource sharing"], "pts": 3},
    "H45": {"tier": "hard", "q": " What design pattern ensures a class has only one instance and provides a global point of access to it?", "ans": ["singleton"], "pts": 3},
    "H46": {"tier": "hard", "q": " What is the standard port number for HTTP traffic?", "ans": ["80"], "pts": 3},
    "H47": {"tier": "hard", "q": " What network utility intercepts and logs traffic passing over a digital network?", "ans": ["packet sniffer", "wireshark"], "pts": 3},
    "H48": {"tier": "hard", "q": " In Bash scripting, what environment variable contains the exit status of the most recently executed command?", "ans": ["$?"], "pts": 3},
    "H49": {"tier": "hard", "q": " What programming paradigm treats computation as the evaluation of mathematical functions and avoids state changes?", "ans": ["functional programming", "functional"], "pts": 3},
    "H50": {"tier": "hard", "q": " What C++ dynamic cast is evaluated at runtime to ensure a safe downcast in an inheritance hierarchy?", "ans": ["dynamic_cast"], "pts": 3},

    # --- ☣️ LEVEL 0 (BOSS) - 10 Questions (50 Points) ---
    "B1":  {"tier": "boss", "q": "🔴 **DEEP CORE GATE 1** 🔴\n 4-digit Hex Handshake: `[H1][H2][H3][H4]`\n1️⃣ H1 is prime > 5.\n2️⃣ H2 is square of H4.\n3️⃣ H3 = (H1 XOR H2).\n4️⃣ Sum of all decimal values = 32.", "ans": ["B4F2"], "pts": 50},
    "B2":  {"tier": "boss", "q": "🔴 **DEEP CORE GATE 2** 🔴\n Decrypt the cipher: `KHOOR ZRUOG` (Shift -3)", "ans": ["hello world"], "pts": 50},
    "B3":  {"tier": "boss", "q": "🔴 **DEEP CORE GATE 3** 🔴\n What is the exact decimal value of a 64-bit maximum unsigned integer?", "ans": ["18446744073709551615"], "pts": 50},
    "B4":  {"tier": "boss", "q": "🔴 **DEEP CORE GATE 4** 🔴\n Convert the binary string `01000010 01101111 01110100` to ASCII text.", "ans": ["bot"], "pts": 50},
    "B5":  {"tier": "boss", "q": "🔴 **DEEP CORE GATE 5** 🔴\n What is the internal execution time of a single instruction cycle on a 4.0 GHz processor? (Answer in picoseconds)", "ans": ["250", "250ps", "250 ps"], "pts": 50},
    "B6":  {"tier": "boss", "q": "🔴 **DEEP CORE GATE 6** 🔴\n Provide the standard subnet mask in dotted-decimal format for a /24 CIDR block.", "ans": ["255.255.255.0"], "pts": 50},
    "B7":  {"tier": "boss", "q": "🔴 **DEEP CORE GATE 7** 🔴\n Solve the bitwise operation: `(14 & 7) ^ (3 | 1)`", "ans": ["5"], "pts": 50},
    "B8":  {"tier": "boss", "q": "🔴 **DEEP CORE GATE 8** 🔴\n Trace the pointer arithmetic:\n`int a[] = {3, 6, 9, 12};`\n`int *p = a;`\n`*(p + 2) = *p + *(p + 3) - 1;`\nWhat is the final decimal value of `a[2]`?", "ans": ["14"], "pts": 50},
    "B9":  {"tier": "boss", "q": "🔴 **DEEP CORE GATE 9** 🔴\n A secure server network is assigned the CIDR block `10.0.5.0/28`. Calculate the exact number of *usable* host IP addresses available on this specific subnet.", "ans": ["14"], "pts": 50},
    "B10": {"tier": "boss", "q": "🔴 **DEEP CORE GATE 10** 🔴\n A perfectly balanced binary search tree contains exactly 127 nodes in total. What is the mathematical height of this tree? (Assume a tree with only a root node has a height of 0).", "ans": ["6"], "pts": 50},
}

EASY_KEYS = [k for k, v in ALL_QUESTIONS.items() if v["tier"] == "easy"]
MID_KEYS =  [k for k, v in ALL_QUESTIONS.items() if v["tier"] == "mid"]
HARD_KEYS = [k for k, v in ALL_QUESTIONS.items() if v["tier"] == "hard"]
BOSS_KEYS = [k for k, v in ALL_QUESTIONS.items() if v["tier"] == "boss"]

MENU_CLEAN = """🛡️ **PROTOCOL 7: SELECT YOUR UPLINK**
-----------------------------------------------------
Click a button below to initialize a connection.

🟢 **Easy** — 10 Easy Questions
🟡 **Medium** — 10 Medium Questions
🔴 **Hard** — 10 Hard Questions
💀 **Standard** — The Full 30 Questions Campaign + Deep Core
-----------------------------------------------------
**INSTRUCTIONS:**
🔹 Type `q` to view your overall mission grid and progress.
🔹 Type `easy`, `mid`, or `hard` to list your unsolved targets for that tier.
🔹 Type a number (e.g., `1`) to open that specific terminal.
🔹 Submit answers by typing directly into the chat.
🔹 Type `swap` to pay points and reroll your current active terminal, swapping costs 1 point for normal terminals and 10 points for boss terminals.
🔹 Type `exit` at any time to sever the connection and wipe your progress."""


MENU_ACTIVE = """🛡️ **PROTOCOL 7: ACTIVE UPLINK**
-----------------------------------------------------
⚠️ **ACTIVE {mode} UPLINK DETECTED.**
You must type `exit` to sever your current connection before you can select a new mode.
-----------------------------------------------------
**INSTRUCTIONS:**
🔹 Type `q` to view your overall mission grid and progress.
🔹 Type `easy`, `mid`, or `hard` to list your unsolved targets for that tier.
🔹 Type a number (e.g., `1`) to open that specific terminal.
🔹 Submit answers by typing directly into the chat.
🔹 Type `swap` to pay points and reroll your current active terminal, swapping costs 1 point for normal terminals and 10 points for boss terminals.
🔹 Type `exit` at any time to sever the connection and wipe your progress."""