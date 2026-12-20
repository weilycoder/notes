---
title: Pohlig–Hellman algorithm
date: 2025-11-19 19:48:05
updated: 2025-11-19 21:48:05
categories:
  - OI
tags:
  - math(oi)
  - number-theory
  - discrete-logarithm
---

## Algo I（BSGS）

+ **Input:** 一个阶为 $n$ 的循环群 $\left\langle g\right\rangle$，群中元素 $h$．
+ **Output:** 一个整数 $x\in\left\{0,1,\ldots n-1\right\}$，使得 $g^x=h$．
  1. 计算 $m:=\left\lceil\sqrt{n}\right\rceil$，将 $x$ 重写为 $im+j$，这里 $0\leqslant i,j\lt m$．
  2. 对于每个 $j$，计算 $h\cdot g^{-j}$，插入哈希表．
  3. 对于每个 $i$，在哈希表中查询 $g^{im}$，直到查询到一对 $i,j$ 满足 $g^{im}=h\cdot g^{-j}$．
  4. 返回 $im+j$．

该算法可以在 $O\left(\sqrt{n}\right)$ 的时空复杂度内计算离散对数．

## Algo II 处理素数幂阶群

+ **Input.** 一个阶为 $n=p^{e}$ 的循环群 $\left \langle g \right \rangle$，群中元素 $h$．
+ **Output.** 一个整数 $x\in\left\{0,1,\ldots n-1\right\}$，使得 $g^x=h$．
  1. 初始化 $x_0:=0$．
  2. 计算 $\gamma:=g^{p^{e-1}}$，根据拉格朗日定理，该元素阶为 $p$．
  3. 对于所有的 $k\in\left\{0,1,\ldots,e-1\right\}$，执行：
     1. 计算 $h_k:=\left(g^{-x_{k}}h\right)^{p^{e-1-k}}$，有 $h_k\in\left\langle\gamma\right\rangle$．
     2. 使用 BSGS 算法，计算 $d_k\in\left\{0,1,\ldots,p-1\right\}$，使得 $\gamma^{d_k}=h_k$，消耗时间 $O\left(\sqrt{p}\right)$．
     3. 令 $x_{k+1}:=x_{k}+p^kd_k$．
  4. 返回 $x_e$．

该算法可以在时间复杂度 $O\left(e\sqrt{p}\right)$ 内计算离散对数．

## Algo III 通用算法

+ **Input.** 一个阶为 $n$ 的循环群 $\left\langle g\right\rangle$，群中元素 $h$，质因数分解式 $n=\prod\limits_{i=1}^{r}p_{i}^{e_i}$．

+ **Output.** 一个整数 $x\in\left\{0,1,\ldots n-1\right\}$，使得 $g^x=h$．

  1. 对于每个 $i\in\left\{1,2,\ldots,r\right\}$，执行：

     1. 计算 $g_i:=g^{n/p_{i}^{e_i}}$，该元素的阶为 $p_{i}^{e_i}$．
     2. 计算 $h_i:=h^{n/p_{i}^{e_i}}$，有 $h_i\in\left\langle g_i\right\rangle$．
     3. 使用 **Algo II** 计算 $x_i$ 使得 $g_i^{x_i}=h_i$．

  2. 求解方程组
     $$
     x\equiv x_i\pmod{p_i^{e_i}}\quad\forall i\in\left\{1,2,\ldots r\right\}
     $$
  3. 返回 $x$．

算法复杂度为 $\mathcal O\left(\sum\limits_{i}e_i\left(\log n+\sqrt{p_i}\right)\right)$，这里 $n$ 的质因数分解为 $n=\prod\limits_{i}p_i^{e_i}$。
