Score : $100$ points

### Problem Statement

JOI-kun is playing on a sand beach. He makes a sandcastle. The sandcastle made by JOI-kun is contained in a rectangular region in the sand beach. The rectangular region consists of cells of $H$ horizontal rows and $W$ vertical columns. The cell in the $i$-th row ($1 \le i \le H$) from the north and the $j$-th column ($1 \le j \le W$) from the west has height $A_{i,j}$. **Note that the values of $A_{i,j}$ are different from each other.**

To the sandcastle, JOI-kun performed the following actions.

1. First, JOI-kun chose a cell, and he started moving from the chosen cell.
2. Then, he moved from the current cell to an adjacent cell in one of the four direction. He had to move to a cell which is lower than the current cell. He repeated this zero or more times.

Finally, if we view the cells he visited from above, the cells form a rectangle.

Given the information of the height $A_{i,j}$ of each cell, write a program which calculates the number of possible rectangles formed by the the cells JOI-kun visited.

### Input

Read the following data from the standard input. Given values are all integers.

~~~
$H$ $W$
$A_{1,1}$ $A_{1,2}$ $\cdots$ $A_{1,W}$
$A_{2,1}$ $A_{2,2}$ $\cdots$ $A_{2,W}$
$\vdots$
$A_{H,1}$ $A_{H,2}$ $\cdots$ $A_{H,W}$
~~~

### Output

Write one line to the standard output. The output should contain the number of possible rectangles formed by the cells JOI-kun visited.

### Constraints

- $H \ge 1$.
- $W \ge 1$.
- $H \times W \le 50\,000$.
- $1 \le A_{i,j} \le 10\,000\,000$ ($1 \le i \le H$, $1 \le j \le W$).
- $A_{i_1,j_1} \ne A_{i_2,j_2}$ ($1 \le i_1 \le H$, $1 \le j_1 \le W$, $1 \le i_2 \le H$, $1 \le j_2 \le W$, $(i_1, j_1) \ne (i_2, j_2)$).

### Subtasks

1. ($9$ points) $H = 1$.
2. ($10$ points) $H \times W \le 100$.
3. ($5$ points) $H \times W \le 1\,500$.
4. ($56$ points) $H \times W \le 7\,000$.
5. ($20$ points) No additional constraints.

### Sample Input 1

~~~
1 5
2 4 7 1 5
~~~

### Sample Output 1

~~~
10
~~~

Since there are $10$ possible rectangles formed by the cells JOI-kun visited, output $10$.

![](https://img.atcoder.jp/joi2022ho/t5-1.png)

This sample input satisfies the constraints of all Subtasks.

### Sample Input 2

~~~
3 2
18 10
19 12
17 13
~~~

### Sample Output 2

~~~
15
~~~

Since there are $15$ possible rectangles formed by the cells JOI-kun visited, output $15$.

![](https://img.atcoder.jp/joi2022ho/t5-2.png)

This sample input satisfies the constraints of Subtasks $2, 3, 4, 5$.

### Sample Input 3

~~~
3 5
83 47 36 38 40
13 10 26 68 67
15 19 20 70 90
~~~

### Sample Output 3

~~~
65
~~~

For example, the following rectangles can be formed by the cells JOI-kun visited. Since there are $65$ possible rectangles in total, output $65$.

![](https://img.atcoder.jp/joi2022ho/t5-3.png)

This sample input satisfies the constraints of Subtasks $2, 3, 4, 5$.
