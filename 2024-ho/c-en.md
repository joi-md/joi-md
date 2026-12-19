<style>
.joi2024ho-race-table { overflow-x: auto; }
.joi2024ho-race-table th, .joi2024ho-race-table td { border: 1px solid #ccc; padding: 3px 7px; }
.joi2024ho-race-table th { background-color: #f5f5f5; }
</style>

Score : $100$ points

### Problem Statement

JOI Avenue is a road of length $L$ in an east-west direction. The place of $l$ meters ($0 \le l \le L$) from the west end on the road is called “position $l$”.

The first marathon race in JOI Avenue is going to be held this year. The race has a different regulation from normal one, which is described in the following:

- Before the race, $N$ balls are located on the road. The $i$-th ball ($1 \le i \le N$) is located at position $X_i$. Multiple balls may be located at the same position.
- The participant starts at the designated position.
- The participant collects all $N$ balls and finishes at the designated position. When this is achieved within the designated time limit, one **completes the race**. However, once the participant collect a ball, they must not put the ball on the road, otherwise they will be disqualified from the race.

The starting and finishing position, and the time limit, are not yet announced, but it is known that they are chosen from $Q$ scenarios. The $j$-th scenario ($1 \le j \le Q$) is that, the participant starts at position $S_j$, finishes at position $G_j$, and the time limit is $T_j$ seconds.

Rie is participating in the marathon race. She spends $1$ second to collect $1$ ball. She spends $x + 1$ seconds to move $1$ meter, where $x$ is the number of balls she is carrying.

Write a program which, given the information of JOI Avenue, the positions of balls, and the scenarios, determines whether there exists a way for Rie to complete the race, for each scenario.

### Input

Read the following data from the standard input.

~~~
$N$ $L$
$X_{1}$ $X_{2}$ $\cdots$ $X_{N}$
$Q$
$S_{1}$ $G_{1}$ $T_{1}$
$S_{2}$ $G_{2}$ $T_{2}$
$\vdots$
$S_{Q}$ $G_{Q}$ $T_{Q}$
~~~

### Output

Write $Q$ lines to the standard output. On the $j$-th line ($1 \le j \le Q$), output `Yes` if there exists a way for Rie to complete the race for scenario $j$, and `No` otherwise.

### Constraints

- $1 \le N \le 500\,000$.
- $1 \le L \le 500\,000$.
- $0 \le X_i \le L$ ($1 \le i \le N$).
- $1 \le Q \le 500\,000$.
- $0 \le S_j \le L$ ($1 \le j \le Q$).
- $0 \le G_j \le L$ ($1 \le j \le Q$).
- $1 \le T_j \le 500\,000$ ($1 \le j \le Q$).
- Given values are all integers.

### Subtasks

1. ($7$ points) $N \le 7$, $Q \le 10$, $S_j = 0$, $G_j = 0$ ($1 \le j \le Q$).
2. ($7$ points) $N \le 7$, $Q \le 10$.
3. ($10$ points) $N \le 14$, $Q \le 10$.
4. ($28$ points) $N \le 100$, $Q \le 10$.
5. ($10$ points) $N \le 2\,000$, $Q \le 10$.
6. ($19$ points) $N \le 2\,000$.
7. ($19$ points) No additional constraints.

### Sample Input 1

~~~
3 100
30 80 30
3
0 100 403
0 100 300
0 100 262
~~~

### Sample Output 1

~~~
Yes
Yes
No
~~~

In the 1st scenario, the participant starts at position $0$, finishes at position $100$, and the time limit is $403$ seconds. Rie can complete the race in $263$ seconds, which is within the time limit, in the following way. Therefore, output `Yes` in the 1st line.

<div class="joi2024ho-race-table" markdown="1">

| Order | Action | Time (sec.) | Total Time (sec.) |
| :---: | :---: | :---: | :---: |
| $1$ | Start at position $0$ and move to position $30$. | $30$ | $30$ |
| $2$ | Collect the 1st ball. | $1$ | $31$ |
| $3$ | Collect the 3rd ball. | $1$ | $32$ |
| $4$ | Move from position $30$ to position $80$. | $150$ | $182$ |
| $5$ | Collect the 2nd ball. | $1$ | $183$ |
| $6$ | Move from position $80$ to position $100$, and complete the race. | $80$ | $263$ |

</div>

In the 2nd scenario, the starting and finishing position is the same as the 1st scenario, but the time limit is $300$ seconds. Rie can complete the race in $263$ seconds, which is within the time limit, in the same way as above. Therefore, output `Yes` in the 2nd line.

In the 3rd scenario, the starting and finishing position is the same as the 1st and the 2nd scenarios, but the time limit is $262$ seconds. There does not exist a way for Rie to complete the race within the time limit. Therefore, output `No` in the 3rd line.

This sample input satisfies the constraints of Subtasks $2, 3, 4, 5, 6, 7$.

### Sample Input 2

~~~
3 100
30 80 30
3
0 0 403
0 0 300
0 0 262
~~~

### Sample Output 2

~~~
Yes
No
No
~~~

In the 1st scenario, the participant starts at position $0$, finishes at position $0$, and the time limit is $403$ seconds. Rie can complete the race in $403$ seconds, which is within the time limit, in the following way. Therefore, output `Yes` in the 1st line.

<div class="joi2024ho-race-table" markdown="1">

| Order | Action | Time (sec.) | Total Time (sec.) |
| :---: | :---: | :---: | :---: |
| $1$ | Start at position $0$ and move to position $30$. | $30$ | $30$ |
| $2$ | Collect the 1st ball. | $1$ | $31$ |
| $3$ | Move from position $30$ to position $80$. | $100$ | $131$ |
| $4$ | Collect the 2nd ball. | $1$ | $132$ |
| $5$ | Move from position $80$ to position $30$. | $150$ | $282$ |
| $6$ | Collect the 3rd ball. | $1$ | $283$ |
| $7$ | Move from position $30$ to position $0$, and complete the race. | $120$ | $403$ |

</div>

In the 2nd and the 3rd scenarios, the starting and finishing position is the same as the 1st scenario, but the time limit is $300$ seconds and $262$ seconds, respectively. There does not exist a way for Rie to complete the race within the time limit, for both scenarios. Therefore, output `No` in the 2nd and the 3rd line.

This sample input satisfies the constraints of Subtasks $1, 2, 3, 4, 5, 6, 7$.

### Sample Input 3

~~~
6 100
0 50 100 0 50 100
4
20 70 600
70 20 600
10 40 600
40 10 600
~~~

### Sample Output 3

~~~
No
Yes
No
Yes
~~~

This sample input satisfies the constraints of Subtasks $2, 3, 4, 5, 6, 7$.
