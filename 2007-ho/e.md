配点 : $20$ 点

### 問題文

モビールは動く芸術品として広く親しまれている．IOI 日本委員会では，JOI を広報するためにモビールを作成することになった．JOI 広報用モビールは，棒，紐 (ひも)，錘 (おもり) の $3$ 種類の要素を用いて，次のように構成される．

- 棒の一方の端は青に，もう一方の端は赤に塗られている．
- 棒は両端以外の $1$ 箇所を支点として紐でつるされる．
- 支点から赤の端までの長さも支点から青の端までの長さも正整数である．
- 棒の両端には，紐で錘か他の棒をつるす．
- 錘は紐を用いてどれかの棒の一端につるされる．
- 錘には何もつるさない．
- 錘の重さは正整数である．
- 紐のうち $1$ 本だけは，片方の端をある棒をつるすためにその棒の支点に結ばれ，もう一方の端は他のどの構成要素とも結ばれていない．他の紐は全て次のいずれかを満たす．
    - ある棒の端とある棒の支点を結ぶ．
    - ある棒の端とある錘を結ぶ．

ただし，どの棒においても，バランスが取れている必要がある．棒と紐の重さは無視できるほど軽いので，棒と紐の重さは全て $0$ であるとみなして解答せよ．つまり，それぞれの棒について，

<blockquote markdown="1">
（その棒の赤の端より下につるされている錘の重さの総計）<br>
$\times {}$（その棒の支点から赤の端までの長さ）<br>
${} = {}$（その棒の青の端より下につるされている錘の重さの総計）<br>
$\times {}$（その棒の支点から青の端までの長さ）
</blockquote>

であるとき，その棒はバランスが取れているとせよ．

<div class="joih2007-mobile-figures">
<figure><img src="https://img.atcoder.jp/joi2007ho/e-ja-1-b8f5055070.png" width="175" alt=""><figcaption>簡単なモビールの例</figcaption></figure>
<figure><img src="https://img.atcoder.jp/joi2007ho/e-ja-2-483ba338a0.png" width="176" alt=""><figcaption>バランスが取られていないのでモビールではない例</figcaption></figure>
</div>

<div class="joih2007-mobile-figures">
<figure><img src="https://img.atcoder.jp/joi2007ho/e-ja-3-e9ba5effc6.png" width="212" alt=""><figcaption>モビールの例</figcaption></figure>
<figure><img src="https://img.atcoder.jp/joi2007ho/e-ja-4-244518f0a8.png" width="209" alt=""><figcaption>モビールではない例</figcaption></figure>
</div>

どのような長さの棒をどのように結びモビールを構成するかは既に決まっているのだが，錘の重さがまだ決まっていない．モビールは軽い方がつりやすいため，なるべく軽いモビールを作りたい．前述したようにどの棒もバランスを取りながら，モビールの総重量を最小にするような錘の付け方を求め，そのときのモビールの総重量を出力するプログラムを作れ．プログラムには以下のモビールの構成に関する情報が与えられる．

- 棒の本数 $n$
- 各棒ごとの情報 (棒の番号は $1$ から $n$)
    - 支点から赤の端までの長さと支点から青の端までの長さの比
    - 赤の端につるす棒の番号 (錘をつるす場合は $0$)
    - 青の端につるす棒の番号 (錘をつるす場合は $0$)

<div class="joih2007-mobile-figures">
<figure><img src="https://img.atcoder.jp/joi2007ho/e-ja-5-836cabfe18.png" width="166" alt=""><figcaption>この構成で最軽量のモビール</figcaption></figure>
<figure><img src="https://img.atcoder.jp/joi2007ho/e-ja-6-4c75774a04.png" width="195" alt=""><figcaption>最軽量ではないモビール</figcaption></figure>
</div>

### 入力

$1$ 行目にはモビールに使われている棒の本数 $n$ が書かれている．続く $n$ 行 ($1 \leqq n \leqq 100$) には，各々の棒のデータが書かれている．$i + 1$ 行目 ($1 \leqq i \leqq n$) には，$4$ つの整数 $p, q, r, b$ が空白を区切りとして書かれており，棒 $i$ において，支点から赤の端までの長さと支点から青の端までの長さの比が $p : q$ であり，赤の端につるされる棒の番号が $r$ であり，青の端につるされる棒の番号が $b$ であることを表している．ただし，棒番号 $0$ は錘がつるされることを表している．また，どの入力においても，モビールの重量の最小値を $w$ とし，入力中で比を表すのに用いられる正整数の最大値を $L$ とすると，$wL < 2^{31}$ を満たす．

### 出力

出力は $1$ 行だけであり，モビールの重量を出力する．

### 入力例 1

~~~
1
6 9 0 0
~~~

### 出力例 1

~~~
5
~~~

### 入力例 2

~~~
4
3 2 0 4
1 3 0 0
4 4 2 1
2 2 0 0
~~~

### 出力例 2

~~~
40
~~~

<style>
.joih2007-mobile-figures { display: flex; flex-wrap: wrap; justify-content: center; gap: 1em; margin: 1em 0; }
.joih2007-mobile-figures figure { max-width: 240px; margin: 0; text-align: center; }
.joih2007-mobile-figures img { max-width: 100%; height: auto; }
</style>
