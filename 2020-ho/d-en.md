Score : $100$ points

### Problem Statement

There are $N$ cities in JOI Kingdom, numbered from $1$ to $N$. There are $M$ bus lines connecting cities, numbered from $1$ to $M$. The $i$-th bus line ($1 \le i \le M$) runs from the city $U\_i$ to the city $V\_i$, and its fare is $C\_i$ yen. On the $i$-th bus line ($1 \le i \le M$), a passenger cannot get on the bus in a city other than the city $U\_i$. Also, a passenger cannot get off the bus in a city other than the city $V\_i$. There may be more than one bus lines from a city to another city.

The Olympic Games will be held in JOI Kingdom soon. President K is the Minister of Transport of JOI Kingdom. President K will choose at most one bus line, and invert its direction without changing its fare just before the Olympic Games. Namely, if he chooses the $i$-th bus line ($1 \le i \le M$), it will not run from the city $U\_i$ to the city $V\_i$ during the Olympic Games; instead, it will run from the city $V\_i$ to the city $U\_i$. The cost to invert the direction is $D\_i$ yen, and it will be paid by President K. In order to avoid confusion, it is not allowed to invert the direction during the Olympic Games.

Since President K is the Minister of Transport, during the Olympic Games, he will make a round trip between the city $1$ and the city $N$ using the bus lines. By choosing (or not choosing) a bus line to be inverted appropriately, he wants to minimize the sum of the cost of the round trip and the cost to invert the chosen bus line.

Write a program which, given the number of cities and information of the bus lines, calculates the minimum sum of the cost of the round trip and the cost to invert the chosen bus line. If it is not possible to make a round trip between the city $1$ and the city $N$ by choosing a bus line to be inverted, output $-1$ instead.

### Input

Read the following data from the standard input. Given values are all integers.

~~~
$N$ $M$
$U_1$ $V_1$ $C_1$ $D_1$
$\vdots$
$U_M$ $V_M$ $C_M$ $D_M$
~~~

### Output

Write the minimum sum of the cost of the round trip and the cost to invert the chosen bus line to the standard output. If it is not possible to make a round trip between the city $1$ and the city $N$, write $-1$ instead.

### Constraints

- $2 \le N \le 200$.
- $1 \le M \le 50\,000$.
- $1 \le U\_i \le N$ ($1 \le i \le M$).
- $1 \le V\_i \le N$ ($1 \le i \le M$).
- $U\_i \ne V\_i$ ($1 \le i \le M$).
- $0 \le C\_i \le 1\,000\,000$ ($1 \le i \le M$).
- $0 \le D\_i \le 1\,000\,000\,000$ ($1 \le i \le M$).

### Subtasks

1. ($5$ points) $M \le 1\,000$.
2. ($11$ points) $M$ is an even integer, $U\_{2i - 1} = U\_{2i}$, $V\_{2i - 1} = V\_{2i}$, $C\_{2i - 1} = C\_{2i}$ ($1 \le i \le \frac{M}{2}$).
3. ($21$ points) $C\_i = 0$ ($1 \le i \le M$).
4. ($63$ points) No additional constraints.

### Sample Input 1

~~~
4 5
1 2 4 4
1 3 2 1
4 3 1 2
4 1 6 1
2 4 2 5
~~~

### Sample Output 1

~~~
10
~~~

Assume that President K will invert the direction of the 2nd bus line; its cost is $1$ yen. Then, the minimum cost to travel from the city $1$ to the city $4$ will be $6$ yen, and the minimum cost to travel from the city $4$ to the city $1$ will be $3$ yen. Thus, the sum of the cost of the round trip between the city $1$ and the city $4$ and the cost to invert the chosen bus line will be $10$ yen.

Since the sum of the cost of the round trip between the city $1$ and the city $4$ and the cost to invert the chosen bus line cannot be cheaper than $10$ yen, output $10$.

### Sample Input 2

~~~
4 10
1 2 4 4
1 2 4 4
1 3 2 1
1 3 2 1
4 3 1 2
4 3 1 2
4 1 6 1
4 1 6 1
2 4 2 5
2 4 2 5
~~~

### Sample Output 2

~~~
10
~~~

This sample input satisfies the constraints of Subtask $2$.

### Sample Input 3

~~~
4 4
1 2 0 4
1 3 0 1
4 3 0 2
4 1 0 1
~~~

### Sample Output 3

~~~
2
~~~

This sample input satisfies the constraints of Subtask $3$.

### Sample Input 4

~~~
4 5
1 2 4 4
1 3 2 4
4 3 1 5
4 1 6 1
2 4 2 5
~~~

### Sample Output 4

~~~
12
~~~

It is not necessary to invert the direction of a bus line.

### Sample Input 5

~~~
4 5
2 1 4 4
1 3 2 1
4 3 1 2
4 3 6 1
2 4 2 5
~~~

### Sample Output 5

~~~
-1
~~~

In this sample input, there are $2$ bus lines from the city $4$ to the city $3$.
