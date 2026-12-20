---
title: ccpc-11th-Jinan-A
tags:
  - math(oi)
  - number-theory
  - discrete-logarithm
---

> 求 $\bmod 2^{64}$ 意义下的离散对数．

---

赛后推了 $5\mathrm{min}$ + 调了 $20\mathrm{min}$．

---

首先已知常见的 BSGS 是 $O\left(\sqrt{p}\right)$ 的，然后这题 $p=2^{64}$，因此不用考虑．

从这个特殊的模数可以联想到按位求解．

---

先判掉 $a$ 或 $b$ 与 $p$ 不互质的情况，这时显然检查 $a^{0},a^{1},a^{2},a^{3},\ldots,a^{64}$ 即可．

---

假设 $a$ 在 $\bmod 2^{k}$ 意义下的阶是 $2^{p_k}$，且已知

$$
a^{x_{k}} \equiv b \pmod {2^{k}}
$$

考虑递推得到 $x_{k+1}$ 和 $p_{k+1}$．

显然 $p_{k+1}\in\left\{p_{k},p_{k}+1\right\}$，检查一次即可．

而对于 $x_{k+1}$，显然有 $x_{k+1}=x_{k}+t\times 2^{p_{k}}$，这里 $t\in\left\{0,1\right\}$，分别检查即可．

代码输出格式与原题有差异．

```cpp
#include <bits/stdc++.h>
using namespace std;

static constexpr uint64_t fail = numeric_limits<uint64_t>::max();

static uint64_t fast_pow(uint64_t base, uint64_t exp) {
  uint64_t res = 1;
  for (; exp; exp >>= 1) {
    if (exp & 1)
      res *= base;
    base *= base;
  }
  return res;
}

static uint64_t small_x(uint64_t a, uint64_t b) {
  for (uint64_t x = 0, y = 1; x <= 64; ++x, y *= a)
    if (y == b)
      return x;
  return fail;
}

static uint64_t solve(uint64_t a, uint64_t b) {
  if (a % 2 == 0 || b % 2 == 0)
    return small_x(a, b);
  uint64_t x = 0, p = 0;
  for (uint64_t k = 2; k <= 64; ++k) {
    const uint64_t mask = numeric_limits<uint64_t>::max() >> (64 - k);
    uint64_t zero = fast_pow(a, x) & mask;
    uint64_t one = fast_pow(a, x | (1ull << p)) & mask;
    if (zero != (b & mask))
      x |= 1ull << p;
    if (zero != one)
      ++p;
  }
  if (fast_pow(a, x) == b)
    return x;
  return fail;
}

int main() {
  cin.tie(nullptr)->sync_with_stdio(false);
  cin.exceptions(cin.failbit | cin.badbit);
  size_t t;
  cin >> t;
  while (t--) {
    uint64_t a, b;
    cin >> a >> b;
    uint64_t ans = solve(a, b);
    if (ans != fail)
      cout << ans << '\n';
    else
      cout << "broken message" << '\n';
  }
  return 0;
}
```
