Score : $20$ points

### Task

You are given a sequence of $n$ integers $a_1, a_2, \ldots, a_n$ and a positive integer $k$ ($1 \le k \le n$). Write a program which calculates the maximum of the sum of $k$ consecutive integers $S_i = a_i + a_{i+1} + \cdots + a_{i+k-1}$ ($1 \le i \le n - k + 1$).

### Input

The first line contains two space-separated positive integers $n$ ($1 \le n \le 100000$) and $k$ ($1 \le k \le n$) in this order. The <span style="white-space: nowrap;">$(1 + i)$-th</span> line ($1 \le i \le n$) contains $a_i$ ($-10000 \le a_i \le 10000$), which is the $i$-th term of the sequence.

Among the data used for evaluation, $60\%$ of the mark is given for test cases satisfying $n \le 5000$, $k \le 1000$.

### Output

The output should consist of one line, and the line should contain only the maximum of $S_i$.

### Sample Input 1

~~~
5 3
2
5
-4
10
3
~~~

### Sample Output 1

~~~
11
~~~
