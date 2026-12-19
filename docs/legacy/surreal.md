---
title: Surreal Numbers
date: 2025-05-16 17:14:14
updated: "2025-06-07T18:34:16.677+0800"
categories:
  - Math
tags:
  - surreal-numbers
  - games
---

本文可以视为 weilycoder 阅读 [*On Numbers and Games*](../files/ONAG.7z) 的笔记。

## 构造

若 $L,R$ 为任意满足条件的两个 Surreal Number（超现实数，以下简称“数”）构成的集合，则 $\left\{L\mid R\right\}$ 为一个数。

规定：

$$
\tag{0} \forall x_L \in L,x_R \in R\left(x_L\in\mathbf{No}\land x_R\in\mathbf{No}\land x_L \not \geqslant x_R\right).
$$

## 约定

+ 定义 $\mathbf{No}$ 表示全体数构成的类（class）。
+ 若 $x:=\left\{L\mid R\right\}$，则使用 $x_L$ 表示 $L$ 中的元素；$x_R$ 表示 $R$ 中的元素。对于 $x$，也记作 $\left\{x_L\mid x_R\right\}$。
+ $x:=\left\{a,b,c,\dots\mid d,e,f\dots\right\}$ 表示 $x:=\left\{\left\{a,b,c,\dots\right\}\mid\left\{d,e,f,\dots\right\}\right\}$。

## 定义

+ $x\geqslant y$ 和 $x\leqslant y$ 的定义

  $$
  \tag{1}
  \begin{aligned}
    \left(x\geqslant y\right) &\Leftrightarrow \left(\left(\not\exists x_R\leqslant y\right)\land\left(\not\exists y_L\geqslant x\right)\right); \\
    \left(x\leqslant y\right) &\Leftrightarrow \left(y\geqslant x\right)
  \end{aligned}
  $$

+ $x=y$、$x\gt y$、$x\lt y$、$x\ne y$、$x\parallel y$ 的定义

  $$
  \begin{aligned}
    \left(x=y\right) &\Leftrightarrow \left(\left(x\geqslant y\right)\land\left(y\geqslant x\right)\right) \\
    \left(x\gt y\right) &\Leftrightarrow \left(\left(x\geqslant y\right)\land\left(y\not\geqslant x\right)\right) \\
    \left(x\lt y\right) &\Leftrightarrow \left(y\gt x\right) \\
    \left(x\ne y\right) &\Leftrightarrow \lnot\left(x=y\right) \\
    \left(x\parallel y\right) &\Leftrightarrow \left(\left(x\not\geqslant y\right)\land \left(y\not\geqslant x\right)\right)
  \end{aligned}
  $$

+ $x+y$ 的定义

  $$
  \tag{2} x+y:=\left\{x_L+y,x+y_L\mid x_R+y,x+y_R\right\}
  $$

+ $-x$ 的定义

  $$
  \tag{3} -x:=\left\{-x_R\mid -x_L\right\}
  $$

+ $xy$ 的定义

  $$
  \tag{4} xy:=\left\{x_Ly+xy_L-x_Ly_L,x_Ry+xy_R-x_Ry_R\mid x_Ly+xy_R-x_Ly_R,x_Ry+xy_L-x_Ry_L\right\}
  $$

  以下是一个意义更明确的写法，但是不严谨：

  $$
  xy:=\left\{xy-\left(x-x_L\right)\left(y-y_L\right),xy-\left(x_R-x\right)\left(y_R-y\right)\mid xy+\left(x-x_L\right)\left(y_R-y\right),xy+\left(x_R-x\right)\left(y-y_L\right)\right\}
  $$

  有时也使用 $x\cdot y$ 表示两个数相乘。

由于等号 $=$ 的特殊性，需要指出，这里的等号意义比“相等”要弱一些，具体表现在，我们可以构造一种运算 $f$，使得 $x=y$ 与 $f\left(x\right)=f\left(y\right)$ 不等价。

因此，我们规定，定义变量的时候，使用 $:=$ 表示赋值/定义；使用 $\equiv$ 表示两个数的 $L$ 和 $R$ 分别相等（称为全等/恒等，递归定义，这时若 $x\equiv y$，则显然可以将式子中的一切 $y$ 替换为 $x$）。

**code**
这里使用 Python(3.13) 编写了一个简单的 Surreal Number 的类，对象不可变，支持了 $\geqslant,\leqslant,+,-,\times$（`__ge__`, `__le__`, `__add__`, `__neg__`, `__sub__`, `__mul__`）；可以使用 `is` 运算判断两个数全等。

由于 Python hashable 对象的相关 feature，定义 `__eq__` 为 $=$ 会导致一些冲突，而定义 `__eq__` 为 $\equiv$（`is`）会导致歧义；故不定义 `__eq__` 方法。

方便验证一些数的大小关系。

```python
# pylint: disable=line-too-long,invalid-name

"""Surreal Numbers"""

from __future__ import annotations

from functools import lru_cache
from typing import Iterable


class SurrealNumber:
    """A surreal number represented by two sets of surreal numbers."""

    aliases: dict[SurrealNumber, str] = {}
    No: dict[tuple[frozenset[SurrealNumber], frozenset[SurrealNumber]], SurrealNumber] = {}

    L: frozenset[SurrealNumber]
    R: frozenset[SurrealNumber]

    def __new__(
        cls,
        left: Iterable[SurrealNumber] = (),
        right: Iterable[SurrealNumber] = (),
        name: str = "",
    ) -> SurrealNumber:
        """Create a new surreal number or return an existing one."""
        key = (frozenset(left), frozenset(right))
        if not all(isinstance(x, SurrealNumber) for x in key[0]):
            raise TypeError("Left set must contain only surreal numbers.")
        if not all(isinstance(x, SurrealNumber) for x in key[1]):
            raise TypeError("Right set must contain only surreal numbers.")
        if key not in cls.No:
            instance = super().__new__(cls)
            instance.L, instance.R = key
            cls.No[key] = instance
        if name != "":
            cls.No[key].set_alias(name)
        return cls.No[key]

    def set_alias(self, name: str) -> None:
        """Set an alias for the surreal number."""
        if self in self.aliases:
            raise ValueError(f"Alias already exists for {self}")
        self.aliases[self] = name

    @lru_cache(maxsize=1 << 24)
    def __ge__(self, other: SurrealNumber) -> bool:
        """Check if this surreal number is greater than or equal to another."""
        return not any(right <= other for right in self.R) and not any(left >= self for left in other.L)

    @lru_cache(maxsize=1 << 24)
    def __le__(self, other: SurrealNumber) -> bool:
        """Check if this surreal number is less than or equal to another."""
        return other >= self

    @lru_cache(maxsize=1 << 24)
    def __add__(self, other: SurrealNumber) -> SurrealNumber:
        """Add two surreal numbers."""
        return SurrealNumber(
            {xL + other for xL in self.L} | {self + yL for yL in other.L},
            {xR + other for xR in self.R} | {self + yR for yR in other.R},
        )

    @lru_cache(maxsize=1 << 24)
    def __neg__(self) -> SurrealNumber:
        """Negate the surreal number."""
        return SurrealNumber({-x for x in self.R}, {-x for x in self.L})

    @lru_cache(maxsize=1 << 24)
    def __sub__(self, other: SurrealNumber) -> SurrealNumber:
        """Subtract two surreal numbers."""
        return self + (-other)

    @lru_cache(maxsize=1 << 24)
    def __mul__(self, other: SurrealNumber) -> SurrealNumber:
        """Multiply two surreal numbers."""
        L1 = {xL * other + self * yL - xL * yL for xL in self.L for yL in other.L}
        L2 = {xR * other + self * yR - xR * yR for xR in self.R for yR in other.R}
        R1 = {xL * other + self * yR - xL * yR for xL in self.L for yR in other.R}
        R2 = {xR * other + self * yL - xR * yL for xR in self.R for yL in other.L}
        return SurrealNumber(L1 | L2, R1 | R2)

    @lru_cache(maxsize=1 << 24)
    def to_string(self, alias: bool = True) -> str:
        """Return a string representation of the surreal number."""
        if alias and self in self.aliases:
            return self.aliases[self]
        left_str = ", ".join(sorted(x.to_string(alias) for x in self.L))
        right_str = ", ".join(sorted(x.to_string(alias) for x in self.R))
        return f"{{{left_str} | {right_str}}}"

    def __repr__(self) -> str:
        """Return a string representation of the surreal number."""
        return self.to_string()

    def __str__(self) -> str:
        """Return a string representation of the surreal number."""
        return self.to_string()
```

## 超限归纳

不加说明地引入“超限归纳法”。

假设一个性质 $P$ 满足：$\left(P\left(x_L\right)\land P\left(x_R\right)\right)\Rightarrow P\left(x\right)$，则任意数 $x$ 都满足性质 $P\left(x\right)$。

二元形式为，若 $P$ 满足：$\left(P\left(x_L,y\right)\land P\left(x_R,y\right)\land P\left(x,y_L\right)\land P\left(x,y_R\right)\right)\Rightarrow P\left(x,y\right)$，则任意数 $x,y$ 满足 $P\left(x,y\right)$。

没有归纳起点 $P\left(0\right)$ 的原因留给读者思考。

## 博弈

我们同样允许表达式 $x=\left\{L\mid R\right\}$，这里 $L,R$ 不满足 $\mathrm{\left(0\right)}$。

由于这种形式在非公平博弈中被引入，我们称它为博弈（game）。

（值得指出的是，公平博弈属于非公平博弈，因此 Nim 数也可以使用博弈表述）。

显然博弈也应该满足超限归纳法。

## 创造日

由于数的定义是递归进行的，因此每个数的构造必须依赖曾经构造的数。但当我们还没有构造任何一个数的时候，我们所能使用的数集只有 $\varnothing$。

因此，我们在最开始的时候只能构造 $\left\{\mid\right\}$，我们将它称为 $0$。我们不妨称这是第 $0$ 天。

接下来，我们可以使用 $0$ 作为 $L$ 或 $R$ 中的元素，因此可以构造出 $\left\{0\mid \right\}$ 和 $\left\{\mid 0\right\}$，分别称它们为 $1$ 和 $-1$，并称这时为第 $1$ 天。

如此不断进行下去，第 $n$ 天构造的所有数中，$n$ 是最大的一个，而 $-n$ 是最小的一个。

由于允许无限集合的出现，这个过程可以持续到第 $\omega$ 天，并可以继续下去。由此可以看到，Surreal Numbers 的数量至少和序数同样多，这样 $\mathbf{No}$ 不能成为一个集合（set）而只能成为一个类（class）。

![Surreal Numbers](../image/ONAG-22.png)

## 一些构造

$$
\begin{aligned}
  0 &= \left\{\mid\right\} \\
  1 &= \left\{0\mid\right\} \\
  -1 &=\left\{\mid 0\right\} \\
  2 &= \left\{1\mid\right\}=\left\{0,1\mid\right\}=\cdots \\
  -2 &= \left\{\mid -1\right\}=\left\{\mid -1,0\right\}=\cdots \\
  \frac{1}{2} &= \left\{0\mid 1\right\}=\left\{-1,0\mid 1\right\}=\cdots \\
  &\cdots \\
  \omega &= \left\{0,1,2,\cdots,\mid\right\} \\
  \epsilon &= \left\{0\mid 1,\frac{1}{2},\frac{1}{4},\cdots\right\} \\
  \frac{1}{3} &= \left\{\frac{1}{4},\frac{1}{4}+\frac{1}{16},\cdots\mid \frac{1}{2},\frac{1}{2}-\frac{1}{8},\cdots\right\} \\
  &\cdots
\end{aligned}
$$

可以验证，上述命名符合我们使用实数的习惯（$1+1=2,0\lt 1\lt 2,\cdots$）。

这里给出一个可以简化比较的引理：

+ 若 $y\not\geqslant x$，则 $\left\{y,x_L\mid x_R\right\}=x$；
+ 若 $y\not\leqslant x$，则 $\left\{x_L\mid y,x_R\right\}=x$。

## 诸运算性质和全序域

若无说明，以下定理适用于全体博弈。

### 比较运算律

#### 等号的自反性

$$
\tag{T0}
\begin{align*}
  \tag{i} x \not\geqslant x_R \\
  \tag{ii} x_L \not\geqslant x \\
  \tag{iii} x \geqslant x \\
  \tag{iv} x = x
\end{align*}
$$

**Proof**
1. 将定义中的 $y$ 使用 $x_R$ 替换，发现一定有 $x_R\leqslant x_R'$，因此 $x\geqslant x_R$ 不成立。
2. 同理可证。
3. 令 $y:=x$，我们已经证明不存在 $x_R\leqslant y$ 且不存在 $y_L\geqslant x$，因此 $x\geqslant y$。
4. 由等号的定义得。

#### 不等号的传递性

$$
\tag{T1}
\left(\left(x\geqslant y\right)\land \left(y\geqslant z\right)\right) \Rightarrow x\geqslant z
$$

**Proof**
因为 $x\geqslant y$，因此不存在 $x_R\leqslant y$，由归纳假设，不存在 $x_R\leqslant z$，同理得不存在 $z_L\geqslant x$，因此命题成立。

$\mathrm{\left(T1\right)}$ 的推论很多，下面列出一部分：

$$
\begin{align*}
  \tag{i} \left(\left(x\leqslant y\right)\land \left(y\leqslant z\right)\right) &\Rightarrow x\leqslant z \\
  \tag{ii} \left(\left(x=y\right)\land \left(y=z\right)\right) &\Rightarrow x=z \\
  \tag{iii} \left(\left(x=y\right)\land \left(y\ne z\right)\right) &\Rightarrow x\ne z \\
  \tag{iv} \left(\left(x=y\right)\land \left(y\geqslant z\right)\right) &\Rightarrow x\geqslant z \\
  \tag{v} \left(\left(x\geqslant y\right)\land \left(y=z\right)\right) &\Rightarrow x\geqslant z \\
  \tag{vi} \left(\left(x\geqslant y\right)\land \left(y\gt z\right)\right) &\Rightarrow x\gt z \\
  \tag{vii} \left(\left(x\gt y\right)\land \left(y\geqslant z\right)\right) &\Rightarrow x\gt z \\
  \tag{viii} \left(\left(x=y\right)\land \left(y\gt z\right)\right) &\Rightarrow x\gt z \\
  \tag{ix} \left(\left(x\gt y\right)\land \left(y=z\right)\right) &\Rightarrow x\gt z \\
  \tag{x} \left(\left(x\geqslant y\right)\land \left(y\not\leqslant z\right)\right) &\Rightarrow x\not\leqslant z \\
  \tag{xi} \left(\left(x\not\leqslant y\right)\land \left(y\geqslant z\right)\right) &\Rightarrow x\not\leqslant z \\
  \tag{xii} \left(\left(x=y\right)\land \left(y\parallel z\right)\right) &\Rightarrow x\parallel z
\end{align*}
$$

**Proof**
+ $\mathrm{\left(i\right)}$：将 $\mathrm{T1}\left(x,y,z\right)$ 换成 $\mathrm{T1}\left(z,y,x\right)$ 即可；
+ $\mathrm{\left(ii\right)}$：由 $\mathrm{\left(T1\right)}$ 和 $\mathrm{\left(i\right)}$ 得；
+ $\mathrm{\left(iii\right)}$：反证，不成立由 $\mathrm{\left(ii\right)}$ 得矛盾；
+ $\mathrm{\left(iv\right)}$：显然是 $\mathrm{\left(T1\right)}$ 的子集；
+ $\mathrm{\left(v\right)}$：同上；
+ $\mathrm{\left(vi\right)}$：由 $\mathrm{\left(T1\right)}$ 得 $x\geqslant z$，又 $x=z$ 导出矛盾；
+ $\mathrm{\left(vii\right)}$：与 $\mathrm{vi}$ 类似；
+ $\mathrm{\left(viii\right)}$：$\mathrm{\left(vi\right)}$ 的子集；
+ $\mathrm{\left(ix\right)}$：$\mathrm{\left(vii\right)}$ 的子集；
+ $\mathrm{\left(x\right)}$：反证法；
+ $\mathrm{\left(xi\right)}$：反证法；
+ $\mathrm{\left(xii\right)}$：由 $\mathrm{\left(x\right)}$ 和 $\mathrm{\left(xi\right)}$ 得。

尽量选用了大于号形式的结果，如果将 $x,z$ 轮换，可以得到小于号形式的结果（就像 $\mathrm{\left(i\right)}$）。

#### 不等号的连接性

这条定理需要用到 $\mathrm{\left(0\right)}$，因此对于博弈不适用。

$$
\tag{T2}
\begin{aligned}
  \forall &\left(x\in\mathbf{No}\right)\left(\forall x_L,x_R \left(x_L\lt x\lt x_R\right)\right) \\
  \forall &\left(x,y\in\mathbf{No}\right)\left(x\leqslant y\lor y\leqslant x\right)
\end{aligned}
$$

**Proof**
1. 已经证明 $x\not\geqslant x_R$，故只需证明 $x_R\geqslant x$。根据定义，它成立当且仅当 $x_{RR}\leqslant x$ 或 $x_R\leqslant x_L$。若前者成立，根据归纳假设，有 $x_R\lt x_{RR}\leqslant x$。而后者根据 $\mathrm{\left(0\right)}$ 不成立。
2. 若 $x\not\geqslant y$，则 $x_R\leqslant y$ 或 $x\leqslant y_L$，即 $x\lt x_R\leqslant y$ 或 $x\leqslant y_L\lt y$。

因此，$\mathbf{No}$ 是**全序**的

### 加法运算律

$$
\tag{T3}
\begin{align*}
  x+0 &\equiv x \\
  x+y &\equiv y+x \\
  \left(x+y\right)+z &\equiv x+\left(y+z\right)
\end{align*}
$$

**Proof**
$$
\begin{aligned}
  x+0
  &\equiv \left\{x_L+0\mid x_R+0\right\} \\
  &\equiv \left\{x_L\mid x_R\right\} \\
  &\equiv x \\
  x+y
  &\equiv \left\{x_L+y,x+y_L\mid x_R+y,x+y_R\right\} \\
  &\equiv \left\{y+x_L,y_L+x\mid y+x_R,y_R+x\right\} \\
  &\equiv \left\{y_L+x,y+x_L\mid y_R+x,y+x_R\right\} \\
  &\equiv y+x \\
  \left(x+y\right)+z
  &\equiv \left\{\left(x+y\right)_L+z,\left(x+y\right)+z_L\mid \cdots\right\} \\
  &\equiv \left\{\left(x_L+y\right)+z,\left(x+y_L\right)+z,\left(x+y\right)+z_L\mid\cdots\right\} \\
  &\equiv \left\{x_L+\left(y+z\right),x+\left(y_L+z\right),x+\left(y+z_L\right)\mid\cdots\right\} \\
  &\equiv \cdots \\
  &\equiv x+\left(y+z\right)
\end{aligned}
$$

$x+0\equiv x$ 意味着 $0$ 是加法单位元，这也是我们将 $\left\{\mid\right\}$ 称为 $0$ 的原因。

### 减法（相反数）运算律

$$
\tag{T4}
\begin{align*}
  \tag{i} -\left(x+y\right) &\equiv \left(-x\right)+\left(-y\right) \\
  \tag{ii} -\left(-x\right) &\equiv x \\
  \tag{iii} x+\left(-x\right) &= 0
\end{align*}
$$

**Proof**
$\mathrm{\left(i\right)}$ 和 $\mathrm{\left(ii\right)}$ 是显然的：

$$
\begin{aligned}
  -\left(x+y\right)
  &\equiv -\left\{x_L+y,x+y_L\mid x_R+y,x+y_R\right\} \\
  &\equiv \left\{-\left(x_R+y\right),-\left(x+y_R\right)\mid -\left(x_L+y\right),-\left(x+y_L\right)\right\} \\
  &\equiv \left\{-x_R-y,-x-y_R\mid -x_L-y,-x-y_L\right\} \\
  &\equiv \left(-x\right)+\left(-y\right) \\
  -\left(-x\right)
  &\equiv -\left\{-x_R\mid -x_L\right\} \\
  &\equiv \left\{x_L\mid x_R\right\} \\
  &\equiv x \\
\end{aligned}
$$

---

注意 $\mathrm{\left(iii\right)}$ 中的符号不是 $\equiv$。

若 $x+\left(-x\right)\not\geqslant 0$，则存在 $\left(x+\left(-x\right)\right)_R\leqslant 0$，即 $x+\left(-x_L\right)\leqslant 0$ 或 $x_R+\left(-x\right)\leqslant 0$，但是后者不成立，因为根据归纳假设，有 $x_L+\left(-x_L\right)\geqslant 0$ 和 $x_R+\left(-x_R\right)\geqslant 0$。同理 $x+\left(-x\right)\not\leqslant 0$ 不成立。故 $x+\left(-x\right)=0$。

顺便，后文中将 $x+\left(-y\right)$ 记为 $x-y$。

### 等式/不等式的基本性质（加法消去律）

$$
\tag{T5}
y\geqslant z \Leftrightarrow x+y\geqslant x+z
$$

**Proof**
若 $x+y\geqslant x+z$，则不会有

$$
x+y_R\leqslant x+z\lor x+y\leqslant x+z_L
$$

根据归纳假设，等价于不会有 $y_R\leqslant z\lor y\leqslant z_L$，因此 $y\geqslant z$。

---

若 $x+y\not\geqslant x+z$，则有

$$
x_R+y\leqslant x+y\lor x+y_R\leqslant x+z\lor x+y\leqslant x_L+z\lor x+y\leqslant x+z_L
$$

此时如果 $y\geqslant z$ 成立，则

$$
x_R+y\leqslant x+y\lor x+y_R\leqslant x+y\lor x+z\leqslant x_L+z\lor x+z\leqslant x+z_L
$$

以上的每个式子都将导出矛盾。

综上所述，$y\geqslant z\Leftrightarrow x+y\geqslant x+z$。

这条定理也有不少推论，简单列一下：

$$
\begin{align*}
  \forall a=b,c=d &: a+c=b+d \\
  \forall a=b,c\leqslant d &: a+c\leqslant b+d \\
  \forall a\leqslant b,c\leqslant d &: a+c\leqslant b+d \\
  \forall a\lt b,c\leqslant d &: a+c\lt b+d \\
  \forall a\not\leqslant b,c\geqslant d &: a+c\not\leqslant b+d
\end{align*}
$$

顺便，请注意 $\exists a\not\leqslant b, c\not\leqslant d:a+c\leqslant b+d$，例如 $a=c=\ast,b=d=0$，这里 $\ast=\left\{0\mid 0\right\}$。

### 加法的封闭性

$$
\tag{T6}
\begin{align*}
  \tag{i} 0\in\mathbf{No} \\
  \tag{ii} x\in\mathbf{No}\Rightarrow -x\in\mathbf{No} \\
  \tag{iii} x,y\in\mathbf{No}\Rightarrow x+y\in\mathbf{No}
\end{align*}
$$

**Proof**
由于不存在 $0_L$ 和 $0_R$，因此不存在 $0_L\geqslant 0_R$，故 $0\in\mathbf{No}$。

---

由于 $x_L\lt x\lt x_R$ 且 $x_L,x_R\in\mathbf{No}$，因此 $-x_R\lt -x\lt -x_L$ 且 $-x_R,-x_L\in\mathbf{No}$。

---

容易得到

$$
x_L+y,x+y_L\lt x+y\lt x_R+y,x+y_R
$$

同时 $x_L+y,x+y_L,x_R+y,x+y_R\in\mathbf{No}$。

根据这些定理，$\mathbf{No}$ 在 $+$ 运算下构成**全序交换群**。

### 乘法运算律

$$
\tag{T7}
\begin{align*}
  x\cdot 0 &\equiv 0 \\
  x\cdot 1 &\equiv 1 \\
  xy &\equiv yx \\
  \left(-x\right)y &\equiv x\left(-y\right) \\
  &\equiv -xy \\
  \left(x+y\right)z &= xz+yz \\
  \left(xy\right)z &= x\left(yz\right)
\end{align*}
$$

容易证明但证明较繁，故略。

值得指出的是，$=$ 连接的定律是由于 $x+\left(-x\right)=0$ 使用等号连接。

### 乘法的封闭性、等式的基本性质与排序不等式

$$
\tag{T8}
\begin{align*}
  \tag{i} \forall x,y\in\mathbf{No} &\Rightarrow xy\in\mathbf{No} \\
  \tag{ii} \forall x_1,x_2,y\in\mathbf{No}\land x_1=x_2 &\Rightarrow x_1y=x_2y \\
  \tag{iii} \forall x_1,x_2,y_1,y_2\in\mathbf{No}\land x_1\leqslant x_2\land y_1\leqslant y_2 &\Rightarrow x_1y_2+x_2y_1\leqslant x_1y_1+x_2y_2
\end{align*}
$$

$\mathrm{\left(iii\right)}$ 中不等式严格当且仅当条件中两个不等式均严格。

原文没有为 $\mathrm{\left(ii\right)},\mathrm{\left(iii\right)}$ 标注 $\cdot\in\mathbf{No}$，但根据证明可以推断，且不满足时可以举出反例。

另外，其实 $\mathrm{\left(ii\right)},\mathrm{\left(iii\right)}$ 不需要均满足 $\cdot\in\mathbf{No}$，但是我懒得讨论了，毕竟乘法对于博弈的用途不大。

**Proof**

首先，我们将 $\mathrm{\left(iii\right)}$ 记为 $P\left(x_1,x_2,y_1,y_2\right)$。

考虑证明 $\mathrm{\left(i\right)}$，只需要

$$
x_{L_1}y+xy_L-x_{L_1}y_L\lt x_{L_2}y+xy_R-x_{L_2}y_R
$$

如果 $x_{L_1}\leqslant x_{L_2}$，有

$$
x_{L_1}y+xy_L-x_{L_1}y_L\leqslant x_{L_2}+xy_{L}-x_{L_2}y_L\lt x_{L_2}y+xy_R-x_{L_2}y_R
$$

上式需要 $P\left(x_{L_1},x_{L_2},y_L,y\right)$ 和 $P\left(x_{L_2},x,y_L,y_R\right)$。

若 $x_{L_2}\leqslant x_{L_1}$，则

$$
x_{L_1}y+xy_L-x_{L_1}y_L\lt x_{L_1}y+xy_R-x_{L_1}y_R\leqslant x_{L_2}y+xy_R-x_{L_2}y_R
$$

这需要 $P\left(x_{L_2},x_{L_1},y,y_R\right)$ 和 $P\left(x_{L_1},x,y_L,y_R\right)$。

根据归纳假设 $\mathrm{\left(iii\right)}$，以上的 $4$ 个条件应该全部成立，故 $\mathrm{\left(i\right)}$ 成立。

---

考虑 $\mathrm{\left(ii\right)}$，这需要

$$
\begin{aligned}
  \left(x_1y\right)_L\lt x_2y \\
  \left(x_1y\right)_R\gt x_2y \\
  \left(x_2y\right)_L\lt x_1y \\
  \left(x_2y\right)_R\gt x_1y \\
\end{aligned}
$$

根据乘法定义

$$
\begin{aligned}
x_{1_L}y+x_1y_L-x_{1_L}y_L &\lt x_2y \\
x_{1_R}y+x_1y_R-x_{1_L}y_R &\lt x_2y \\
x_{1_L}y+x_1y_R-x_{1_L}y_R &\gt x_2y \\
x_{1_R}y+x_1y_L-x_{1_R}y_L &\gt x_2y \\
x_{2_L}y+x_2y_L-x_{2_L}y_L &\lt x_1y \\
x_{2_R}y+x_2y_R-x_{2_L}y_R &\lt x_1y \\
x_{2_L}y+x_2y_R-x_{2_L}y_R &\gt x_1y \\
x_{2_R}y+x_2y_L-x_{2_R}y_L &\gt x_1y \\
\end{aligned}
$$

利用归纳假设 $\mathrm{\left(iii\right)}$ 并移项：

$$
\begin{aligned}
x_2y_L+x_{1_L}y &\lt x_2y+x_{1_L}y_L \\
x_2y_R+x_{1_R}y &\lt x_2y+x_{1_L}y_R \\
x_2y_R+x_{1_L}y &\gt x_2y+x_{1_L}y_R \\
x_2y_L+x_{1_R}y &\gt x_2y+x_{1_R}y_L \\
x_1y_L+x_{2_L}y &\lt x_1y+x_{2_L}y_L \\
x_1y_R+x_{2_R}y &\lt x_1y+x_{2_L}y_R \\
x_1y_R+x_{2_L}y &\gt x_1y+x_{2_L}y_R \\
x_1y_L+x_{2_R}y &\gt x_1y+x_{2_R}y_L \\
\end{aligned}
$$

以 $x_2y_L+x_{1_L}y\lt x_2y+x_{1_L}y_L$ 为例，其等价于 $P\left(x_{1_L},x_2,y_L,y\right)$，即 $P\left(x_{2_L},x_2,y_L,y\right)$，根据归纳假设 $\mathrm{\left(iii\right)}$，后者成立。

---

考虑 $\mathrm{\left(iii\right)}$，注意到 $x_1=x_2$ 或 $y_1=y_2$ 的情况都可以从 $\mathrm{\left(ii\right)}$ 得到，因此只需要考虑 $x_1\lt x_2$ 且 $y_1\lt y_2$。

既然 $x_1\lt x_2$，则 $x_1\lt x_{1_R}\leqslant x_2$ 或 $x_1\leqslant x_{2_L}\lt x_2$。以前者为例，$P\left(x_1,x_2,y_1,y_2\right)$ 可以从 $P\left(x_1,x_{1_R},y_1,y_2\right)$ 和 $P\left(x_{1_R},x_2,y_1,y_2\right)$ 得到，其中后者是归纳假设。

总之，我们只需要考虑

$$
\begin{aligned}
  P\left(x_L,x,y_L,y\right) \\
  P\left(x_L,x,y,y_R\right) \\
  P\left(x,x_R,y_L,y\right) \\
  P\left(x,x_R,y_L,y\right)
\end{aligned}
$$

这等价于

$$
\left(xy\right)_L\lt xy\lt \left(xy\right)_R
$$

这样，已经证明全部的数构成**全序环**。

#### 推论

$$
\tag{T9} x,y\in\mathbf{No}\land x\geqslant 0\land y\geqslant 0\Rightarrow xy\geqslant 0
$$

**Proof**
应用 $P\left(0,x,0,y\right)$ 即可。

### 乘法逆元

对于 $x\gt 0$，定义

$$
\tag{5}
x^{-1}=\left\{0,\dfrac{1+\left(x_R-x\right)\left(x^{-1}\right)_L}{x_R},\dfrac{1+\left(x_L-x\right)\left(x^{-1}\right)_R}{x_L}\mid \dfrac{1+\left(x_L-x\right)\left(x^{-1}\right)_L}{x_L},\dfrac{1+\left(x_R-x\right)\left(x^{-1}\right)_R}{x_R}\right\}
$$

式中的 $x_L,x_R$ 同样只取正数。

请注意 $x^{-1}$ 是递归定义的，甚至在定义中使用了 $x^{-1}$ 的左右项，这可以理解为 $x^{-1}$ 的左右项是由旧的项递推生成的。我们保证了 $\exists x^{-1}_L\equiv0$，这可以看作是递归定义的起点。

另外，$\dfrac{\alpha}{\beta}$ 定义为 $\alpha\cdot\beta^{-1}$（按照习惯）。

---

$$
\tag{T10}
\begin{align*}
  \tag{i} x\left(x^{-1}\right)_L &\lt 1\lt x\left(x^{-1}\right)_R \\
  \tag{ii} x^{-1}&\in\mathbf{No} \\
  \tag{iii} \left(x\cdot x^{-1}\right)_L&\lt 1\lt \left(x\cdot x^{-1}\right)_R \\
  \tag{iv} x\cdot x^{-1}&=1
\end{align*}
$$

以上 $x\gt 0$。

**Proof**
简便起见，令 $y=x^{-1}$。

观察到 $y$ 的项的定义满足：

$$
y^{\prime\prime}=\dfrac{1+\left(x^{\prime}-x\right)y^{\prime}}{x^{\prime}}
$$

这里 $y^{\prime}$ 是比 $y^{\prime\prime}$ “更早”定义的项；$x^{\prime}$ 是 $x$ 的非 $0$ 项。

上式可以写成

$$
1-xy^{\prime\prime}=\left(1-xy^{\prime}\right)\dfrac{x^{\prime}-x}{x^{\prime}}
$$

这表明，若 $y^{\prime}$ 满足 $\mathrm{\left(i\right)}$，则 $y^{\prime\prime}$ 也满足，而起点 $0$ 满足 $\mathrm{\left(i\right)}$。

---

显然没有 $y_L\geqslant y_R$。

---

$xy$ 的项的形式为 $x^{\prime}y+xy^{\prime}-x^{\prime}y^{\prime}$，后者可以写为 $1+x^{\prime}\left(y-y^{\prime\prime}\right)$。

---

由 $\mathrm{\left(iii\right)}$ 易得。


至此，已经证明 $\mathbf{No}$ 是一个**全序域**。

*另外需要指出的是，通常语境下，**群**（**group**）、**环**（**ring**）、**域**（**field**）均用于描述 **集合**（**set**）而不是 **类**（**class**）。原文将前三个术语进行了首字母大写，来和通常语义区分，这里统一注明。*

---

更进一步地，*Clive Bach* 发现了平方根的定义，对于非负数 $x$ 及其正项，有

$$
\sqrt{x}=y=\left\{\sqrt{x_L},\dfrac{x+y_Ly_R}{y_L+y_R}\mid \sqrt{x_R},\dfrac{x+y_Ly_{L\ast}}{y_L+y_{L\ast}},\dfrac{x+y_Ry_{R\ast}}{y_R+y_{R\ast}}\right\}
$$

另外，*Martin Kruskal* 指出，$\dfrac{1}{x}$ 的项也可以写成

$$
\dfrac{1-\prod\left(1-\dfrac{x}{x_i}\right)}{x}
$$
