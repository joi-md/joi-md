Score : $100$ points

### Problem Statement

There are $N$ cities in JOI Country, numbered from $1$ through $N$. The cities are connected by $N - 1$ roads. The $i$-th road ($1 \le i \le N - 1$) connects the cities $A\_i$ and $B\_i$ bidirectionally. From any city to any city, it is possible to travel using some roads.

JOI Country has some local specialities. Each kind of speciality is assigned an integer between $1$ and $M$, inclusive (some integer may not correspond to any speciality in JOI Country). Each city produces one kind of speciality. The city $j$ ($1 \le j \le N$) produces the speciality $C\_j$. Multiple cities may produce the same kind of speciality.

We define the distance between two cities as the minimum number of roads needed to pass to travel from one to the other. For the city $x$ ($1 \le x \le N$), we say the city $y$ ($1 \le y \le N$, $y \ne x$) is a unique city if for any city $z$ ($1 \le z \le N$, $z \ne x$, $z \ne y$) the distance between the cities $x$ and $y$ is different from the distance between the cities $x$ and $z$.

Mr. K, the Minister of Transport in JOI Country, wants to know for each $j$ ($1 \le j \le N$), the number of kinds of specialities produced in the unique cities for the city $j$.

Write a program which, given the information of roads in JOI Country and the kind of specialities produced in each city, calculates for each city, the number of kinds of specialities produced in the unique cities for it.

### Input

Read the following data from the standard input.

~~~
$N$ $M$
$A_1$ $B_1$
$\vdots$
$A_{N - 1}$ $B_{N - 1}$
$C_1$ $\cdots$ $C_N$
~~~

### Output

Write $N$ lines to the standard output. The $j$-th line ($1 \le j \le N$) should contain the number of kinds of specialities produced in the unique cities for the city $j$.

### Constraints

- $2 \le N \le 200\,000$.
- $1 \le M \le N$.
- $1 \le A\_i \le N$ ($1 \le i \le N - 1$), $1 \le B\_i \le N$ ($1 \le i \le N - 1$).
- $A\_i \ne B\_i$ ($1 \le i \le N - 1$).
- From any city to any city, it is possible to travel using some roads.
- $1 \le C\_j \le M$ ($1 \le j \le N$).

### Subtasks

1. ($4$ points) $N \le 2\,000$.
2. ($32$ points) $M = 1$.
3. ($32$ points) $M = N$, $C\_j = j$ ($1 \le j \le N$).
4. ($32$ points) No additional constraints.

### Sample Input 1

~~~
5 4
1 2
2 3
3 4
3 5
1 2 1 2 4
~~~

### Sample Output 1

~~~
2
0
1
1
1
~~~

The unique cities for the city $1$ are the cities $2$ and $3$, in which the specialities $2$ and $1$ are produced, so the answer is $2$.

There are no unique cities for the city $2$, so the answer is $0$.

The unique city for the city is the city $1$, in which the speciality $1$ is produced, so the answer is $1$.

The unique cities for the city $4$ are the cities $1$ and $3$, in both of which the speciality $1$ is produced, so the answer is $1$.

The unique cities for the city $5$ are the cities $1$ and $3$, in both of which the speciality $1$ is produced, so the answer is $1$.

Note that there does not exist a speciality $3$.

### Sample Input 2

~~~
7 1
1 2
2 3
3 4
4 5
5 6
6 7
1 1 1 1 1 1 1
~~~

### Sample Output 2

~~~
1
1
1
0
1
1
1
~~~

This sample input satisfies the constraints for the subtask $2$.

### Sample Input 3

~~~
10 10
2 6
5 8
10 8
1 4
10 6
4 5
10 7
6 9
3 7
1 2 3 4 5 6 7 8 9 10
~~~

### Sample Output 3

~~~
4
3
4
2
0
2
2
0
3
2
~~~

This sample input satisfies the constraints for the subtask $3$.

### Sample Input 4

~~~
22 12
9 6
12 13
4 20
21 22
3 19
2 9
6 18
18 11
18 3
16 2
6 4
3 17
16 10
8 16
22 1
16 14
15 8
9 21
2 12
21 5
12 7
1 1 4 8 4 11 7 6 7 11 6 11 10 4 7 5 3 12 9 6 12 2
~~~

### Sample Output 4

~~~
2
0
1
1
1
1
1
0
0
1
2
0
1
1
2
0
2
1
2
3
0
0
~~~
