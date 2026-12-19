Score : $100$ points

### Problem Statement

There are $N$ crossings in the IOI town, numbered from $1$ to $N$. There are $M$ roads, numbered from $1$ to $M$. Each road connects two different crossings in both directions. The road $i$ ($1 \le i \le M$) connects the crossing $A_i$ and the crossing $B_i$. No two different roads connect the same pair of crossings. Each of the roads has a color, which is described as an integer between $1$ and $M$, inclusive. Currently, the color of the road $i$ is $C_i$. More than one road may have the same color.

The JOI Co., Ltd. developed a robot moving around the crossings of the IOI town. Whenever you tell a color to the robot, the robot will find the road with that color, and then the robot will pass through it and moves to the adjacent crossing. However, if there are more than one roads with the told color connected to the current crossing of the robot, it cannot decide which road it should pass through, and will halt.

The robot is currently in the crossing $1$. Your task is to move the robot to the crossing $N$ by telling colors to it. However, it is not always true that the robot can be moved to the crossing $N$. You may change the colors of some of the roads **in advance** so that the robot can be moved to the crossing $N$. It costs $P_i$ yen to change the color of the road $i$ ($1 \le i \le M$) to any color between $1$ and $M$, inclusive.

Write a program which, given the information of the crossings and the roads, calculates the minimum total cost. However, if it is impossible to move the robot to the crossing $N$ even if you change the colors of the roads, output `-1` instead.

### Input

Read the following data from the standard input. Given values are all integers.

~~~
$N$ $M$
$A_{1}$ $B_{1}$ $C_{1}$ $P_{1}$
$\vdots$
$A_{M}$ $B_{M}$ $C_{M}$ $P_{M}$
~~~

### Output

Write one line to the standard output. The output should contain the minimum total cost. However, if it is impossible to move the robot to the crossing $N$ even if you change the colors of the roads, output `-1` instead.

### Constraints

- $2 \le N \le 100\,000$.
- $1 \le M \le 200\,000$.
- $1 \le A_i < B_i \le N$ ($1 \le i \le M$).
- $(A_i, B_i) \ne (A_j, B_j)$ ($1 \le i < j \le M$).
- $1 \le C_i \le M$ ($1 \le i \le M$).
- $1 \le P_i \le 1\,000\,000\,000$ ($1 \le i \le M$).

### Subtasks

1. ($34$ points) $N \le 1\,000$, $M \le 2\,000$.
2. ($24$ points) $P_i = 1$ ($1 \le i \le M$).
3. ($42$ points) No additional constraints.

### Sample Input 1

~~~
4 6
1 4 4 4
3 4 1 3
1 3 4 4
2 4 3 1
2 3 3 2
1 2 4 2
~~~

### Sample Output 1

~~~
3
~~~

You can change the color of the road $4$ from color $3$ to color $4$ at the cost of $1$ yen. You can change the color of the road $6$ from color $4$ to color $2$ at the cost of $2$ yen. The total cost is $3$ yen.

After that, you tell the color $2$ to the robot, then it moves from the crossing $1$ to the crossing $2$. And, you tell the color $4$ to the robot, then it moves to the crossing $4$.

It is impossible to pay less than $3$ yen so that the robot can be moved to the crossing $4$. Hence output $3$.

### Sample Input 2

~~~
5 2
1 4 1 2
3 5 1 4
~~~

### Sample Output 2

~~~
-1
~~~

It is impossible to move the robot to the crossing $5$ even if you change the colors of the roads. Hence output `-1`.

### Sample Input 3

~~~
5 7
2 3 7 1
1 4 5 1
4 5 3 1
3 4 7 1
2 4 3 1
3 5 6 1
1 2 5 1
~~~

### Sample Output 3

~~~
1
~~~

This sample input satisfies the constraints of the subtask $2$.

### Sample Input 4

~~~
13 21
7 10 4 4
3 6 4 7
8 10 4 5
3 9 2 5
1 4 4 5
2 6 4 2
3 11 2 2
3 8 16 2
8 11 16 1
6 10 4 14
6 8 16 6
9 12 16 5
5 13 4 6
1 12 4 7
2 4 4 18
2 9 4 10
2 12 4 6
10 13 4 28
5 7 2 5
5 11 2 16
7 13 4 20
~~~

### Sample Output 4

~~~
7
~~~
