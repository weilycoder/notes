---
title: 无限幂塔方程
date: 2025-07-15T05:45:26.771+0800
updated: 2026-01-03T10:51:19.404+0800
categories:
  - Math
tags:
  - equation
  - fixed-point
  - sequence
  - Calculus
---

![PowerTower](../image/PowerTower.gif)

## 一个解错的方程

考虑方程（注意幂运算是右结合的）

$$
x^{x^{x^{x^{⋰}}}} = 4.
$$

**解？**
既然 $x^{x^{x^{x^{⋰}}}}=4$，则

$$
\begin{aligned}
  x^{4} &= 4 \\
  x &= \sqrt[4]{4} \\
  &= \sqrt{2}
\end{aligned}\quad;
$$

是吗？

如果我们将上述过程抽象，就得到

> 对于方程
> 
> $$
> x^{x^{x^{x^{⋰}}}} = a,
> $$
>
> 方程的根为 $\sqrt[a]{a}$．

那么，$a=2$ 时，方程的根也为 $x=\sqrt{2}$ 了．

这就是说，$\sqrt{2}^{\sqrt{2}^{\sqrt{2}^{⋰}}}$ 既等于 $2$，又等于 $4$．

这是荒谬的，解释只有一个，我们引入了增根，得到的两个方程的解不都是真的解．

## 增根？

**增根！**
为什么会引入增根呢？回想我们解方程时做的变形，例如，我们从 $p$ 式推到 $q$ 式．

通常情况下，我们作等价变形，即

$$
p \leftrightarrow q.
$$

例如利用等式基本定理，在等式两侧同时加、减相同的代数式，或在等式两侧同时乘相同的常数．

但在求解复杂的方程时，我们经常作充分变形，即

$$
p \rightarrow q.
$$

这种情况下，$q$ 是 $p$ 的充分条件（$p\subset q$），因此 $q$ 的解不都是 $p$ 的解．例如，在等式两侧同时乘一个代数式，或在等式两侧同时平方．

这时，我们需要将解 $q$ 得到的结果进行检验．

也有些时候，我们不小心作了必要变形，即

$$
p \leftarrow q.
$$

这时 $p$ 的根不都是 $q$ 的根（$q\subset p$），因此会造成**失根**．这种情况是需要避免的．

那么，我们求解的过程中，哪里可能引入增根呢？

无穷幂塔在形式上不太严格，让我们说得更形式化一些

> 考虑递推数列 $\left\{a_n\right\}$[^1]，满足
>
> $$
> \begin{aligned}
> a_0 &= x, \\
> a_n &= x^{a_{n-1}}\quad \left(n\geqslant 1\right).
> \end{aligned}
> $$
>
> 那么方程实际上就是
>
> $$
> \lim_{n\to\infty}a_n=a.
> $$
>
> 第一步变形，实际上就是对递推式两侧取了极限
>
> $$
> \lim_{n\to\infty}a_n=\lim_{n\to\infty}x^{a_{n-1}},
> $$
>
> 这时，自然有
>
> $$
> \begin{aligned}
> a &= x^{a}; \\
> x &= \sqrt[a]{a}.
> \end{aligned}
> $$
>
因此，根本原因在于，只有下式**确实成立**时，我们才能作上述变形：

$$
\lim_{n\to\infty}a_n=a.
$$

换句话说，若方程有解，则解一定是 $x=\sqrt[a]{a}$，但我们的方法无法排除解不存在的情况．

我们不妨将 $x=\sqrt{2}$ 代入检验一下．

注意到，$a_0=\sqrt{2}\lt 2$，因此 $a_1=\sqrt{2}^{a_0}\lt \sqrt{2}^{2}=2$，数学归纳得 $a_n\lt 2$；因此 $\lim_{n\to\infty}\leqslant 2$．

再验证数列单调，即 $\sqrt{2}^{a_n}\geqslant a_n$，也就是 $\sqrt{2}\geqslant \sqrt[a_n]{a_n}$．由函数 $\sqrt[x]{x}$ 的单调性易证．

因此极限存在且 $\leqslant 2$．

利用递推式两侧取极限的手法，我们容易说明，若极限存在，则极限就是 $2$．

## 最值

让我们考察一下数列 $\left\{a_n\right\}$ 在何时收敛．

先假定数列收敛到 $a_{\infty}$，根据前文，有 $a_{0}=\sqrt[a_{\infty}]{a_{\infty}}\quad$．

由于函数 $\sqrt[x]{x}$ 在 $x=e$ 时取最值 $\sqrt[e]{e}$，因此不可能有 $a_0\gt \sqrt[e]{e}$，即此时极限不存在．

考虑 $a_{0}\leqslant\sqrt[e]{e}$，我们证明此时极限存在．

方便描述，这里设 $a_{0}=\sqrt[\alpha]{\alpha},0\lt\alpha\leqslant e$，显然此时满足 $0\lt a_{0}\leqslant\sqrt[e]{e}$．

### 1 <= alpha <= e

先证明数列有界，考虑利用数学归纳法得到 $a_n\leqslant\alpha$．

1. 首先，显然有 $a_{0}\leqslant\sqrt[\alpha]{\alpha}\leqslant\alpha$．
2. 其次，若对于 $n\leqslant k$ 均有 $a_{n}\leqslant\alpha$，则 $a_{n+1}=a_{0}^{a_{n}}=\sqrt[\alpha]{\alpha}^{a_{n}}\leqslant\sqrt[\alpha]{\alpha}^{\alpha}=\alpha$．

再证明数列单调，即 $a_{n+1}=\sqrt[\alpha]{\alpha}^{a_{n}}\geqslant a_{n}$．

根据函数单调性知识，等价于 $\sqrt[\alpha]{\alpha}\geqslant\sqrt[a_{n}]{a_{n}}$．又 $a_{n}\leqslant\alpha$，证毕．

### 0 < alpha < 1

这里的分析更困难一些，实际上，此时数列未必收敛——它有可能发散到两个点．即数列的奇数列和偶数列分别收敛，但这两个极限未必相等．

#### 1/e <= alpha < 1

此时 $a\in\left[e^{-e},1\right)$，下证此时 $F(a)$ 存在．

令 $\left\{b_n\right\}$ 为 $\left\{a_n\right\}$ 的奇子列或偶子列，即 $b_{n+1}=a^{a^{b_{n}}}$，$b_1=a_1\lor b_1=a_2$．

这里 $a^{a^{x}}$ 显然单调递增，下证明 $a^{a^{x}}-x$ 单调递减．

---

令 $t=a^x$，只需证明 $a^{t}-\log_{a}t$ 随 $t$ 单调递增，即 

$$
\dfrac{\mathrm{d}}{\mathrm{d}t}\left(a^t-\log_{a}t\right)=a^{t}\ln a-\dfrac{1}{t\ln a}\geqslant 0.
$$

上式等价于

$$
ta^{t}\ln^{2}a\leqslant 1.
$$

由于

$$
\dfrac{\mathrm{d}}{\mathrm{d}t}\left(ta^t\right)=\left(1+t\ln a\right)a^t,
$$

易证 $t=-\dfrac{1}{\ln a}=-\log_{a}e$ 时，$ta^t\ln^2 a$ 取最小值 $-\dfrac{\ln a}{e}$，又 $a\geqslant e^{-e}$，因此

$$
ta^t\ln^{2}a\leqslant -\dfrac{\ln a}{e}\leqslant 1.
$$

总之，$a^{a^x}-x$ 单调递减．

又因为 $x=\alpha$ 时 $a^{a^x}-x=0$，因此 $x\lt\alpha$ 时 $a^{a^{x}}\gt x$；$x\gt\alpha$ 时 $a^{a^{x}}\lt x$．

---

若 $n=m$ 时 $b_n=b_m\lt\alpha$，则 $n=m+1$ 时，$b_n=b_{m+1}=a^{a^{b_{m}}}\lt a^{a^{\alpha}}=\alpha$．

因此若 $b_1\lt\alpha$，则 $\forall n:b_{n}\lt\alpha$，此时 $b_{n+1}=a^{a^{b_n}}\gt b_n$，即 $\left\{b_n\right\}$ 单调递增且有界．

同理若 $b_1\gt\alpha$，则 $\left\{b_n\right\}$ 单调递减且有界．

总之 $\left\{a_n\right\}$ 的奇子列或偶子列均收敛．

又因为 $a^{a^{x}}-x$ 单调，其零点唯一，故 $\left\{a_n\right\}$ 的奇子列或偶子列极限一致，即 $\left\{a_n\right\}$ 存在极限．

#### 0 < alpha < 1/e

此时 $a\in\left(0,e^{-e}\right)$．

考虑到 $a^x-x$ 的零点唯一，若 $\left\{a_i\right\}$ 存在极限，则极限必须为 $\alpha$．

记 $f\left(x\right)=a^x$，注意到此时

$$
f^{\prime}\left(\alpha\right) = a^\alpha\ln a = \ln\alpha \lt -1.
$$

因此取 $\epsilon=-1-\ln a\gt 0$，由导数定义和函数极限定义，存在 $\delta\gt 0$，使得任取 $\left\vert x_0-\alpha\right\vert\lt\delta$，满足

$$
\left\vert\dfrac{f\left(x_0\right)-f\left(\alpha\right)}{x_0-\alpha}-\ln a\right\vert\lt\epsilon,
$$

即

$$
\left\vert f\left(x_0\right)-\alpha\right\vert\gt\left\vert x_0-\alpha\right\vert.
$$

取 $\epsilon_0=\delta$，由假设和数列极限定义，存在 $N_0\gt 0$，使得任取 $n\geqslant N_0$，满足 $\left\vert a_n-\alpha\right\vert\lt \epsilon_0=\delta$．

然而，此时有

$$
\left\vert f\left(a_n\right)-\alpha\right\vert=\left\vert a_{n+1}-\alpha\right\vert\gt\left\vert a_n-\alpha\right\vert,
$$

故对于任意 $n\gt N_0$，$\left\vert a_n-\alpha\right\vert\gt\left\vert a_{N_0}-\alpha\right\vert$，矛盾！

因此 $\left\{a_n\right\}$ 极限不存在．

---

值得一提，使得极限 $\lim\limits_{n\to\infty}a\uparrow\uparrow n$[^2] 存在的 $a$ 的取值范围 $\left[e^{-e},e^{1/e}\right]$ 中，$a$ 取其上界或下界时，$a^x$ 与 $\log_{a} x$ 恰存在一个公共点，且在这点有公切线．

## 构造

最后，还剩下一个小问题，对于文章开头的构造，可以构造出多少有理解？

换句话说，方程 $\sqrt[a]{a}=\sqrt[b]{b}$ 有多少有理解满足 $a\ne b$？

两侧同时乘方，得

$$
a^{b} = b^{a}.
$$

不妨设 $b=ka,k\ne 1$，则

$$
\begin{aligned}
  a^{ka} &= \left(ka\right)^{a} \\
  \left(a^{k}\right)^{a} &= \left(ka\right)^{a} \\
  a^{k} &= ka \\
  a^{k-1} &= k \\
\end{aligned}\quad.
$$

因此得到

$$
\begin{cases}
  a &= k^{\frac{1}{k-1}}, \\
  b &= k^{\frac{k}{k-1}}.
\end{cases}
$$

假设 $k$ 可以表示为既约分数 $\dfrac{p}{q}$，则

$$
\begin{cases}
  a &= \left(\dfrac{p}{q}\right)^{\frac{q}{p-q}}, \\
  b &= \left(\dfrac{p}{q}\right)^{\frac{p}{p-q}}.
\end{cases}
$$

若 $p-q=1$，则显然 $a,b$ 恒为有理数．

否则，设 $p-q=\alpha\ne 1$，则 $p,q$ 均为完全 $\alpha$ 次方数，不妨 $p=u^{\alpha},q=v^{\alpha}$．

则有

$$
\begin{aligned}
  \alpha
  &= u^{\alpha}-v^{\alpha} \\
  &= \left(u-v\right)\left(\sum_{i=0}^{\alpha-1}u^{i}v^{\alpha-i-1}\right) \\
  &\geqslant \sum_{i=0}^{\alpha-1}u^{i}v^{\alpha-i-1} \\
  &\geqslant \sum_{i=0}^{\alpha-1}1 \\
  &= \alpha.
\end{aligned}
$$

同时取等当且仅当 $u-v=1$ 且 $u=v=1$，矛盾．

总之，若 $a,b\in\mathbf{Q}$，则 $p-q=1$．

将其代入 $a,b$ 表达式，得

$$
\begin{cases}
  a &= \left(\dfrac{q+1}{q}\right)^{q}, \\
  b &= \left(\dfrac{q+1}{q}\right)^{q+1}.
\end{cases}
$$

$q=1$ 时，即为文章开头的示例 $\left(2,4\right)$．

有趣的是，$q\to\infty$ 时，$a\to e$ 且 $b\to e$．

[^1]: 也可以使用 Kunth 箭头表示，但是处理起来和数列表示其实没啥区别，这里使用一个更接地气的方法．
[^2]: 注释 1 提到的 Kunth 箭头表示法，含义与先前定义的数列极限一致．
