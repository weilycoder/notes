---
title: 多次分块优化区间查询
date: 2025-11-19 20:43:24
updated: 2025-11-19 20:43:24
categories:
  - OI
tags:
  - data-structure
  - blocks
---

一种复杂度优于传统分块且常数低于线段树的（卡常）方法．

大家都知道经典的使用分块维护区间加区间和，具体地，可以将长为 $n$ 的序列分为 $B$ 块，块内的加法操作暴力修改，整块的操作直接打标记．前者的复杂度为 $\mathcal O\left(\dfrac{n}{B}\right)$，后者的复杂度为 $\mathcal O\left(B\right)$．可以取 $B=\mathcal O\left(\sqrt{n}\right)$ 平衡复杂度．

尽管分块的常数远小于其他数据结构，但由于其 $\mathcal O\left(\sqrt{n}\right)$ 的高复杂度，其运行速度常常劣于线段树．

---

考虑进行多次分块，将序列分为 $B_1$ 块，每一块再分为 $B_2$ 块，这样分块的复杂度为 $\mathcal O\left(\dfrac{n}{B_1B_2}+B_1+B_2\right)$，利用均值不等式得取 $B_1=\mathcal O\left(\sqrt[3]{n}\right),B_2=\mathcal O\left(\sqrt[3]{n}\right)$ 时复杂度最优，为 $\mathcal O\left(\sqrt[3]{n}\right)$．

显然可以进一步分块做到 $\mathcal O\left(k\sqrt[k]{n}\right)$ 的复杂度．

---

这里是两次分块维护区间加和区间求和的代码．

```cpp
#include <bits/stdc++.h>
using namespace std;

struct Decompose {
  size_t s;
  vector<int64_t> B0, B1, B2, T1, T2;

  static size_t calc_block_size(size_t n) {
    size_t base_size = max<size_t>(cbrt(n), 1);
    size_t bit = 0, curr_size = 1;
    while (curr_size < base_size)
      curr_size <<= 1, ++bit;
    return bit;
  }

  Decompose(const vector<int64_t> &arr) : s(calc_block_size(arr.size())), B0(arr) {
    B1.resize(((B0.size() - 1) >> s) + 1);
    B2.resize(((B1.size() - 1) >> s) + 1);
    T1.resize(B1.size()), T2.resize(B2.size());
    for (size_t i = 0; i < B0.size(); ++i)
      B1[i >> s] += B0[i];
    for (size_t i = 0; i < B1.size(); ++i)
      B2[i >> s] += B1[i];
  }

  void range_add(size_t l, size_t r, int64_t v) {
    size_t l1 = l >> s, r1 = r >> s;
    size_t l2 = l1 >> s, r2 = r1 >> s;
    if (l2 == r2) {
      if (l1 == r1)
        for (size_t i = l; i <= r; ++i)
          B0[i] += v, B1[l1] += v, B2[l2] += v;
      else {
        for (size_t i = l; i < (l1 + 1) << s; ++i)
          B0[i] += v, B1[l1] += v, B2[l2] += v;
        for (size_t i = r1 << s; i <= r; ++i)
          B0[i] += v, B1[r1] += v, B2[r2] += v;
        for (size_t i = l1 + 1; i < r1; ++i)
          T1[i] += v, B1[i] += v << s, B2[l2] += v << s;
      }
    } else {
      for (size_t i = l; i < (l1 + 1) << s; ++i)
        B0[i] += v, B1[l1] += v, B2[l2] += v;
      for (size_t i = r1 << s; i <= r; ++i)
        B0[i] += v, B1[r1] += v, B2[r2] += v;
      for (size_t i = l1 + 1; i < (l2 + 1) << s; ++i)
        T1[i] += v, B1[i] += v << s, B2[l2] += v << s;
      for (size_t i = l2 + 1; i < r2; ++i)
        T2[i] += v, B2[i] += v << (s << 1);
      for (size_t i = r2 << s; i < r1; ++i)
        T1[i] += v, B1[i] += v << s, B2[r2] += v << s;
    }
  }

  int64_t range_sum(size_t l, size_t r) {
    size_t l1 = l >> s, r1 = r >> s;
    size_t l2 = l1 >> s, r2 = r1 >> s;
    int64_t res = 0;
    if (l2 == r2) {
      if (l1 == r1)
        for (size_t i = l; i <= r; ++i)
          res += B0[i] + T1[l1] + T2[l2];
      else {
        for (size_t i = l; i < (l1 + 1) << s; ++i)
          res += B0[i] + T1[l1] + T2[l2];
        for (size_t i = r1 << s; i <= r; ++i)
          res += B0[i] + T1[r1] + T2[r2];
        for (size_t i = l1 + 1; i < r1; ++i)
          res += B1[i] + (T2[l2] << s);
      }
    } else {
      for (size_t i = l; i < (l1 + 1) << s; ++i)
        res += B0[i] + T1[l1] + T2[l2];
      for (size_t i = r1 << s; i <= r; ++i)
        res += B0[i] + T1[r1] + T2[r2];
      for (size_t i = l1 + 1; i < (l2 + 1) << s; ++i)
        res += B1[i] + (T2[l2] << s);
      for (size_t i = l2 + 1; i < r2; ++i)
        res += B2[i];
      for (size_t i = r2 << s; i < r1; ++i)
        res += B1[i] + (T2[r2] << s);
    }
    return res;
  }
};

int main() {
  cin.tie(nullptr)->sync_with_stdio(false);
  cin.exceptions(cin.failbit | cin.badbit);
  size_t n, m;
  cin >> n >> m;
  vector<int64_t> arr(n);
  for (auto &x : arr)
    cin >> x;
  Decompose decomp(arr);
  for (size_t _ = 0; _ < m; ++_) {
    int op;
    size_t l, r;
    cin >> op >> l >> r;
    --l, --r;
    if (op == 1) {
      int64_t v;
      cin >> v;
      decomp.range_add(l, r, v);
    } else {
      cout << decomp.range_sum(l, r) << '\n';
    }
  }
  return 0;
}
```
