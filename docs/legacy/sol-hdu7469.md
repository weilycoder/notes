---
title: 超维攻坚 (HDU 2024(4))
date: 2025-11-17 23:15:41
updated: 2025-11-17 23:15:41
categories:
  - OI
  - solution
tags:
  - geometry
---

[Link](https://acm.hdu.edu.cn/showproblem.php?pid=7469)

> 给定三维空间内 $n$ 个互异的点，问一组半空间交可能覆盖哪些点集．
>
> $n\leqslant 15$，初始点坐标均为 $\left[0,100\right]$ 中的整数．


---

首先可以观察到一组半空间交一定构成一个三维凸包，因此可以想到一个暴力做法，即枚举所有点集，检查其凸包内是否均为点集内的点．

凸包求解可以直接 $\mathcal O\left(n^3\right)$ 枚举三角形，检查其他点是否均在三角形一侧，若是，则三角形是凸包表面的一部分．

不过，由于这个三维凸包可能退化为二维凸包或一维线段，需要特判一些情况．

这样的复杂度是 $\mathcal O\left(2^{n}\cdot n^4\right)$，还有一些分讨细节．

---

这个做法对我们有一些启发，注意到，对于每个点集，我们要在点集中枚举三角形以求解凸包．

因此，不妨直接在全局中枚举三角形，把形成的所有平面记下来．

同时，由于可能退化为二维凸包，因此对于每个三角形的每条边，需要把过这条边、且垂直于三角形的平面记下来．

进一步，由于还可能退化为线段，因此可以枚举所有线段，对于线段的每个端点，把过这个点、且垂直于线段的平面记下来．

对于每个记下来的平面，可以计算出对应的淘汰集合，由于可以做一个微扰，所以恰好在平面上的点可以被淘汰或不淘汰．

对这些集合的有限并求闭包即可，具体地，可以对于每个集合检查其是否在闭包内．

复杂度是 $\mathcal O\left(n^{4}+n\cdot 2^n\right)$．

```cpp
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;

struct vec3 {
  int32_t i, j, k;

  vec3() = default;
  vec3(int32_t i, int32_t j, int32_t k) : i(i), j(j), k(k) {}

  vec3 operator+(const vec3 &o) const { return {i + o.i, j + o.j, k + o.k}; }
  vec3 operator-(const vec3 &o) const { return {i - o.i, j - o.j, k - o.k}; }
  int32_t operator*(const vec3 &o) const { return i * o.i + j * o.j + k * o.k; }
  vec3 operator%(const vec3 &o) const {
    return {j * o.k - k * o.j, k * o.i - i * o.k, i * o.j - j * o.i};
  }
};

struct plane {
  vec3 n;
  int32_t d;

  plane() = default;
  plane(const vec3 &n, int32_t d) : n(n), d(d) {}
  plane(const vec3 &n, const vec3 &a) : n(n), d(n * a) {}
  plane(const vec3 &a, const vec3 &b, const vec3 &c) : n((b - a) % (c - a)), d(n * a) {}

  int32_t operator()(const vec3 &p) const { return n * p - d; }
};

int main() {
  cin.tie(nullptr)->sync_with_stdio(false);
  cin.exceptions(cin.failbit | cin.badbit);
  size_t t;
  cin >> t;
  while (t--) {
    size_t n;
    cin >> n;
    vector<vec3> points(n);
    for (size_t i = 0; i < n; ++i)
      cin >> points[i].i >> points[i].j >> points[i].k;

    vector<plane> planes;
    for (size_t i = 0; i < n; ++i)
      for (size_t j = 0; j < n; ++j) {
        planes.emplace_back(points[i] - points[j], points[i]);
        planes.emplace_back(points[i] - points[j], points[j]);
      }
    for (size_t i = 0; i < n; ++i)
      for (size_t j = i + 1; j < n; ++j)
        for (size_t k = j + 1; k < n; ++k) {
          vec3 normal = (points[j] - points[i]) % (points[k] - points[i]);
          planes.emplace_back(normal, points[i]);
          planes.emplace_back((points[i] - points[j]) % normal, points[i]);
          planes.emplace_back((points[j] - points[k]) % normal, points[j]);
          planes.emplace_back((points[k] - points[i]) % normal, points[k]);
        }

    vector<uint32_t> visited(static_cast<uint32_t>(1) << n);
    visited.back() = visited.size() - 1;
    for (size_t i = 0; i < planes.size(); ++i) {
      uint32_t lt = 0, eq = 0, gt = 0;
      for (size_t j = 0; j < n; ++j) {
        int32_t res = planes[i](points[j]);
        if (res < 0)
          lt |= static_cast<uint32_t>(1) << j;
        else if (res == 0)
          eq |= static_cast<uint32_t>(1) << j;
        else
          gt |= static_cast<uint32_t>(1) << j;
      }
      visited[lt] = lt;
      visited[gt] = gt;
      visited[lt | eq] = lt | eq;
      visited[gt | eq] = gt | eq;
    }

    for (uint32_t k = 0; k < n; ++k)
      for (uint32_t mask = 0; mask < static_cast<uint32_t>(1) << n; ++mask)
        if (mask & (static_cast<uint32_t>(1) << k))
          visited[mask] |= visited[mask ^ (static_cast<uint32_t>(1) << k)];

    size_t answer = 0;
    for (size_t i = 0; i < visited.size() - 1; ++i)
      if (visited[i] == i)
        ++answer;
    cout << answer << '\n';
  }
  return 0;
}
```
