配点 : $20$ 点

### 問題文

整数 $n$ ($1 \leqq n$) に対し，$n + 1$ 個の `I` と $n$ 個の `O` を `I` から始めて交互に並べてできる文字列を $P\_n$ とする．ここで `I` と `O` はそれぞれ英大文字のアイとオーである．

<div style="text-align:center;" markdown="1">

$\\begin{array}{cl}P\_1&\\texttt{IOI}\\\\P\_2&\\texttt{IOIOI}\\\\P\_3&\\texttt{IOIOIOI}\\\\\\vdots&\\vdots\\\\P\_n&\\underbrace{\\texttt{IOIOIO}\\cdots\\texttt{OI}}\_{\\text{O が }n\\text{ 個}}\\end{array}$

図 1-1　本問で考える文字列 $P\_n$

</div>

整数 $n$ と，`I` と `O` のみからなる文字列 $s$ が与えられた時，$s$ の中に $P\_n$ が何ヶ所含まれているかを出力するプログラムを作成せよ．

### 例

$n$ が $1$，$s$ が `OOIOIOIOIIOII` の場合，$P\_1$ は `IOI` であり，下図 1-2 に示した $4$ ヶ所に含まれている．よって，出力は $4$ である．

<div style="text-align:center;">
<code>OO<u>IOI</u>OIOIIOII</code><br>
<code>OOIO<u>IOI</u>OIIOII</code><br>
<code>OOIOIO<u>IOI</u>IOII</code><br>
<code>OOIOIOIOI<u>IOI</u>I</code>
</div>

図 1-2　$n$ が $1$，$s$ が `OOIOIOIOIIOII` の場合の例

$n$ が $2$，$s$ が `OOIOIOIOIIOII` の場合，$P\_2$ は `IOIOI` であり，下図 1-3 に示した $2$ ヶ所に含まれている．よって，出力は $2$ である．

<div style="text-align:center;">
<code>OO<u>IOIOI</u>OIIOII</code><br>
<code>OOIO<u>IOIOI</u>IOII</code>
</div>

図 1-3　$n$ が $2$，$s$ が `OOIOIOIOIIOII` の場合の例

### 入力

$1$ 行目には整数 $n$ ($1 \leqq n \leqq 1\,000\,000$) が書かれている．

$2$ 行目には整数 $m$ ($1 \leqq m \leqq 1\,000\,000$) が書かれている．$m$ は $s$ の文字数を表す．

$3$ 行目には文字列 $s$ が書かれている．$s$ は `I` と `O` のみからなる．

全ての採点用データで，$2n + 1 \leqq m$ である．採点用データのうち，配点の $50$ % 分については，$n \leqq 100$，$m \leqq 10\,000$ を満たす．

### 出力

出力は，文字列 $s$ に文字列 $P\_n$ が何ヶ所含まれるかを表す $1$ つの整数を含む $1$ 行からなる．

$s$ に $P\_n$ が含まれていない場合は，整数として $0$ を出力せよ．

### 入力例 1

~~~
1
13
OOIOIOIOIIOII
~~~

### 出力例 1

~~~
4
~~~

### 入力例 2

~~~
2
13
OOIOIOIOIIOII
~~~

### 出力例 2

~~~
2
~~~
