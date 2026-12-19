---
title: CF2162G (Div. 3) Beautiful Tree
date: 2025-11-03 22:20:16
updated: 2025-11-03 22:20:16
categories:
  - OI
  - solution
tags:
  - constructive
  - tree
---

[原题链接](https://codeforces.com/problemset/problem/2162/G)

> **中文简化版：**
>
> 对于一个大小为 $n$ 的有标号无根树（标号 $i=1,2,3,\ldots,n$），记其边集为 $E$，定义其权值为
>
> $$
> S = \sum_{\left\{u,v\right\}\in E} \left(u\cdot v\right)
> $$
>
> 给定 $n$，构造一棵树，满足其权值 $S$ 为完全平方数。
>
> + $n\leqslant 2\times 10^{5}$。


---

首先考虑增量构造，瞪了 1 min 后感觉没有前途。

然后考虑调整法，先把所有点连到 $1$ 上，则树的权值为 $S=\frac{(n+2)(n-1)}{2}$，记 $m=\left\lceil\sqrt{S}\right\rceil$。

若 $m^2=S$，则构造完毕。

否则，容易想到将权值调整到 $m^2$，显然 $m^2-S$ 是小于 $\sqrt{2}n+O(1)$ 的，在 $n$ 足够大时小于 $2\left(n-1\right)$。因此有很直接的思路：

+ 当 $m^2-S$ 为偶数时，可以调整 $2$ 连接的点；
+ 当 $m^2-S$ 为奇数时，可以调整 $3$ 连接的点为 $2$，然后调整 $2$ 连接的点。

这里还有一些边界条件，可以在 $m^2-S\leqslant 7$ 时把目标权值换为 $\left(m+1\right)^2$，显然需要增加的权仍小于 $\sqrt{2}n+O(1)$。

然后 $n$ 较小的时候可能没法保证这个增量一定是小于 $2\left(n-1\right)$ 的，特判即可。

懒得 Copy 代码了，给个[提交链接](https://codeforces.com/contest/2162/submission/347214819)吧。

存在其他做法。

---

std 做法惊为天人。

+ 他说，要让 $S=f\left(n\right)^2$；
+ 他说，不妨令 $f\left(n\right)=n$；
+ 他说，让 $2$ 与 $1,3,5,6,7,8,\ldots n-1$ 相连，让 $n$ 与 $1$ 相连，让 $4$ 与 $3$ 相连。
+ 他说，对于 $n\geqslant 6$，构造完毕。
+ 他说，对于 $f\left(n\right)=n+1$，仍可以构造，但这里空太小，写不下。
