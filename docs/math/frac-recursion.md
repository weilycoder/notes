---
title: 一类分式递推数列的通项公式求法
date: "2025-05-31T12:28:18.002+0800"
updated: "2025-05-31T12:28:18.002+0800"
categories:
  - Math
tags:
  - sequence
  - fixed-point
  - general-term
---

考虑数列 $\left\{a_n\right\}$，首项为 $a_0$，且对于 $n\ge 0$，满足

$$
a_{n+1}=\dfrac{sa_n+t}{pa_n+q}
$$

求数列通项。

## (A) $~p=0$

此时递推数列变为

$$
a_{n+1}=\dfrac{s}{q}\cdot a_n+\dfrac{t}{q}
$$

### (a) $~s=q$

此时数列为等差数列，满足

$$
a_n=a_0+\dfrac{nt}{q}
$$

### (b) $~s\ne q$

在数列递推式两侧同时加 $\dfrac{t}{s-q}$：

$$
\begin{aligned}
a_{n+1}+\dfrac{t}{s-q}
&= \dfrac{s}{q}\cdot a_n+\dfrac{t}{q}+\dfrac{t}{s-q} \\
&= \dfrac{s}{q}\cdot \left(a_n+\dfrac{t}{s-q}\right)
\end{aligned}
$$

因此 $\left\{a_n+\dfrac{t}{s-q}\right\}$ 为公比为 $\dfrac{s}{q}$ 的等比数列

故

$$
a_n=\left(a_0+\dfrac{t}{s-q}\right)\cdot \left(\dfrac{s}{q}\right)^n-\dfrac{t}{s-q}
$$

## (B) $~p\ne 0$

### (a) $~t=0$

此时递推公式变为

$$
a_{n+1}=\dfrac{sa_n}{pa_n+q}
$$

#### (1) $~a_0=0$

显然此时为常数列

$$
a_n=0
$$

#### (2) $~a_0\ne 0$

此时满足 $\forall n:a_n\ne 0$。

因此可以在递推公式两侧同时取倒数：

$$
\begin{aligned}
\dfrac{1}{a_{n+1}}
&= \dfrac{pa_n+q}{sa_n} \\
&= \dfrac{q}{s}\cdot\dfrac{1}{a_n}+\dfrac{p}{s}
\end{aligned}
$$

此时 $\left\{\dfrac{1}{a_n}\right\}$ 为 $\mathrm{\left(A\right)}$ 型，需要分两种情况讨论。

##### (i) $~s=q$

此时 $\left\{\dfrac{1}{a_n}\right\}$ 是公差为 $\dfrac{p}{s}$ 的等差数列。

因此

$$
\begin{aligned}
\dfrac{1}{a_n} &= \dfrac{1}{a_0}+\dfrac{np}{s} \\
a_n &= \dfrac{1}{\dfrac{1}{a_0}+\dfrac{np}{s}} \\
&= \dfrac{sa_0}{npa_0 + s}
\end{aligned}
$$

##### (ii) $~s\ne q$

由 $\mathrm{\left(A\right)}$ 中的结论，

$$
\begin{aligned}
\dfrac{1}{a_{n}} &= \left(\dfrac{1}{a_0}+\dfrac{p}{q-s}\right)\cdot\left(\dfrac{q}{s}\right)^n-\dfrac{p}{q-s} \\
a_n &= \dfrac{\left(q-s\right)a_0}{\left(pa_0+q-s\right)\cdot\left(\dfrac{q}{s}\right)^n-pa_0}
\end{aligned}
$$

### (b) $~t\ne 0\land\left(s-q\right)^2+4tp=0$

此时有

$$
a_{n+1}=\dfrac{sa_n-\dfrac{\left(q-s\right)^2}{4p}}{pa_n+q}
$$

等式两侧同时加 $\dfrac{q-s}{2p}$：

$$
\begin{aligned}
a_{n+1}+\dfrac{q-s}{2p}
&= \dfrac{sa_n-\dfrac{\left(q-s\right)^2}{4p}}{pa_n+q}+\dfrac{q-s}{2p} \\
&= \dfrac{q+s}{2pa_n+2q}\cdot\left(a_n+\dfrac{q-s}{2p}\right)
\end{aligned}
$$

#### (i) $~a_0=-\frac{q-s}{2p}$

显然此时数列为常数列。

$$
a_n=-\dfrac{q-s}{2p}
$$

#### (ii) $~a_0\ne -\frac{q-s}{2p}$

此时等式不等于零，将等式两侧同时取倒数：

$$
\dfrac{1}{a_{n+1}+\dfrac{q-s}{2p}}=\dfrac{2pa_n+2q}{q+s}\cdot\dfrac{1}{a_n+\dfrac{q-s}{2p}}
$$

令 $b_n=a_n+\dfrac{q-s}{2p}$，则 $a_n=b_n-\dfrac{q-s}{2p}$。

$$
\begin{aligned}
\dfrac{1}{b_{n+1}}
&= \dfrac{2pb_{n}+q+s}{q+s}\cdot\dfrac{1}{b_n} \\
&= \dfrac{2p}{q+s}+\dfrac{1}{b_n}
\end{aligned}
$$

因此 $\left\{\dfrac{1}{b_n}\right\}$ 构成公差为 $\dfrac{2p}{q+s}$ 的等差数列。

$$
\begin{aligned}
\dfrac{1}{b_n} &= \dfrac{1}{b_0}+\dfrac{2pn}{q+s} \\
\dfrac{1}{a_n+\dfrac{q-s}{2p}} &= \dfrac{1}{a_0+\dfrac{q-s}{2p}}+\dfrac{2pn}{q+s} \\
a_n &= \frac{2p\left(nq-ns+q+s\right)a_0-n\left(q-s\right)^2}{4np^2a_0-2p\left(nq-ns-q-s\right)}
\end{aligned}
$$

### (c) $~t\ne 0\land \left(s-q\right)^2+4tp\ne 0$

令 $\alpha,\beta$ 为 $px^2+\left(q-s\right)x-t=0$ 的根，根据假设，$\alpha\ne\beta$，则：

$$
\begin{aligned}
\alpha &= \dfrac{-q+s-\sqrt{4pt+\left(q-s\right)^2}}{2p} \\
\beta &= \dfrac{-q+s+\sqrt{4pt+\left(q-s\right)^2}}{2p}
\end{aligned}
$$

#### (i) $~a_0\in\left\{\alpha,\beta\right\}$

此时容易验证数列为常数列。

$$
a_n=a_0
$$

#### (ii) $~a_0\notin\left\{\alpha,\beta\right\}$

容易验证 $\forall n: a_n\notin\left\{\alpha,\beta\right\}$。

因此

$$
\begin{align}
a_{n+1}-\alpha &= \dfrac{sa_n+t}{pa_n+q}-\alpha \\
a_{n+1}-\beta &= \dfrac{sa_n+t}{pa_n+q}-\beta
\end{align}
$$

假设 $a_0\notin\left\{\alpha,\beta\right\}$，两式作比，

$$
\begin{aligned}
\dfrac{a_{n+1}-\alpha}{a_{n+1}-\beta} &= \dfrac{\dfrac{sa_n+t}{pa_n+q}-\alpha}{\dfrac{sa_n+t}{pa_n+q}-\beta} \\
&= \dfrac{\alpha pa_n-sa_n+\alpha q-t}{\beta pa_n-sa_n+\beta q-t} \\
&= \dfrac{\left(\alpha p-s\right)a_n-\left(t-\alpha q\right)}{\left(\beta p-s\right)a_n-\left(t-\beta q\right)}
\end{aligned}
$$

注意到

$$
px^2+\left(q-s\right)x-t=0 \Longleftrightarrow x\left(px-s\right)=t-qx
$$

由于 $\alpha,\beta$ 是 $px^2+\left(q-s\right)x-t=0$ 的根，

$$
\begin{aligned}
t-\alpha q=\alpha\left(\alpha p-s\right) \\
t-\beta q=\beta\left(\beta p-s\right)
\end{aligned}
$$

代入递推式：

$$
\begin{aligned}
\dfrac{a_{n+1}-\alpha}{a_{n+1}-\beta}
&= \dfrac{\left(\alpha p-s\right)a_n-\left(t-\alpha q\right)}{\left(\beta p-s\right)a_n-\left(t-\beta q\right)} \\
&= \dfrac{\left(\alpha p-s\right)a_n-\alpha\left(\alpha p-s\right)}{\left(\beta p-s\right)a_n-\beta\left(\beta p-s\right)} \\
&= \dfrac{\alpha p-s}{\beta p-s}\cdot\dfrac{a_n-\alpha}{a_n-\beta}
\end{aligned}
$$

因此 $\left\{\dfrac{a_n-\alpha}{a_n-\beta}\right\}$ 构成等比数列，公比为 $\dfrac{\alpha p-s}{\beta p-s}$。

$$
\dfrac{a_n-\alpha}{a_n-\beta}=\dfrac{a_0-\alpha}{a_0-\beta}\cdot\left(\dfrac{\alpha p-s}{\beta p-s}\right)^n
$$

整理得

$$
a_n=\dfrac{a_0\left(-q\left(\dfrac{q+s+\sqrt{4pt+q^2-2qs+s^2}}{q+s-\sqrt{4pt+q^2-2qs+s^2}}\right)^n+q+s\left(\dfrac{q+s+\sqrt{4pt+q^2-2qs+s^2}}{q+s-\sqrt{4pt+q^2-2qs+s^2}}\right)^n-s+\left(\dfrac{q+s+\sqrt{4pt+q^2-2qs+s^2}}{q+s-\sqrt{4pt+q^2-2qs+s^2}}\right)^n\sqrt{4pt+q^2-2qs+s^2}+\sqrt{4pt+q^2-2qs+s^2}\right)+2t\left(\dfrac{q+s+\sqrt{4pt+q^2-2qs+s^2}}{q+s-\sqrt{4pt+q^2-2qs+s^2}}\right)^n-2t}{a_0\left(2p\left(\dfrac{q+s+\sqrt{4pt+q^2-2qs+s^2}}{q+s-\sqrt{4pt+q^2-2qs+s^2}}\right)^n-2p\right)+q\left(\dfrac{q+s+\sqrt{4pt+q^2-2qs+s^2}}{q+s-\sqrt{4pt+q^2-2qs+s^2}}\right)^n-q-s\left(\dfrac{q+s+\sqrt{4pt+q^2-2qs+s^2}}{q+s-\sqrt{4pt+q^2-2qs+s^2}}\right)^n+s+\left(\dfrac{q+s+\sqrt{4pt+q^2-2qs+s^2}}{q+s-\sqrt{4pt+q^2-2qs+s^2}}\right)^n\sqrt{4pt+q^2-2qs+s^2}+\sqrt{4pt+q^2-2qs+s^2}}
$$

令 $\lambda=\dfrac{q+s+\sqrt{4pt+q^2-2qs+s^2}}{q+s-\sqrt{4pt+q^2-2qs+s^2}}$，

$$
a_n=\dfrac{a_0\left(-q\lambda^n+q+s\lambda^n-s+\lambda^n\sqrt{4pt+q^2-2qs+s^2}+\sqrt{4pt+q^2-2qs+s^2}\right)+2t\lambda^n-2t}{a_0\left(2p\lambda^n-2p\right)+q\lambda^n-q-s\lambda^n+s+\lambda^n\sqrt{4pt+q^2-2qs+s^2}+\sqrt{4pt+q^2-2qs+s^2}}
$$

---

Tag `fixed-point` 的含义是，以上的大部分构造均由求解不动点得到。
