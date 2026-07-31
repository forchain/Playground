# 79. Countries and States

> 难度与建议用时：Medium-1 20 mins

## 题目

平台提供两个异步查询接口：

- `getCountry(index)`：根据国家索引返回国家名。
- `getStates(country)`：根据国家名返回该国的州（或省）列表，每个州为包含 `name` 与 `population` 的字典。

要求实现 `async def solution(index, getCountry, getStates)`：先查出国家名，再查出其州列表，返回人口最多的州名。若国家索引无效或查询链中出现异常，返回 `ind = {index} invalid`。

样例：索引 `0` 输出 `Karnataka`；索引 `1` 输出 `Michigan`；索引 `10000` 输出 `ind = 10000 invalid`。

## 直观理解

想象去一个两层柜台办事：第一层用编号换国家名，第二层用国家名换州列表，最后从列表里挑出人口最多的州。如果第一层就告诉你编号不存在，整个流程立刻停止，并按规定格式报 `ind = {index} invalid`。

## 关键观察

1. 两个查询必须串行：`getStates` 依赖 `getCountry` 的结果，无法并行。
2. 任意环节的失败（索引越界、国家名不存在等）都统一映射为题目要求的无效提示。
3. `max(states, key=lambda s: s["population"])` 在人口相同时稳定返回列表中最先出现的州。

## 算法步骤

1. `await getCountry(index)` 拿到国家名。
2. `await getStates(country)` 拿到该国家的所有州。
3. 若上述任一 `await` 抛出异常，捕获后返回 `f"ind = {index} invalid"`。
4. 用 `max` 按 `population` 字段找出人口最多的州。
5. 返回该州的 `name`。

## 举例走一遍

以 `test_solution.py` 中的数据为例：

- `index = 0`：`getCountry(0)` 返回 `"India"`；`getStates("India")` 返回 `[{name:"Karnataka", population:200}, {name:"Maharashtra", population:130}]`；人口最大为 `200`，输出 `"Karnataka"`。
- `index = 1`：`getCountry(1)` 返回 `"USA"`；`getStates("USA")` 返回 `[{name:"Michigan", population:120}, {name:"Virginia", population:48}]`；输出 `"Michigan"`。
- `index = 10000`：`getCountry(10000)` 抛异常，被 `except Exception` 捕获，返回 `"ind = 10000 invalid"`。

## 复杂度推导

- 两次异步查询本身的时间取决于平台实现，通常视为 `O(1)`。
- `max` 需要遍历全部 `s` 个州，时间复杂度为 `O(s)`。
- 除返回结果外只使用常数额外变量，额外空间复杂度为 `O(1)`。

## 替代方案与权衡

- **先缓存再查询**：如果会对同一国家反复查询，可缓存 `getStates` 结果，但本题只查一次，缓存只会增加复杂度。
- **`sorted` 后取首位**：`sorted(states, key=...)[-1]` 也能得到最大值，但时间复杂度为 `O(s log s)`，比 `max` 的 `O(s)` 更差。

## 代码与测试

实现见 `solution.py`，可执行样例见 `test_solution.py`。本地运行：

```bash
python3 -m unittest -v
```

---

← [上一题: 78. Unique Vowels](../78-unique-vowels/README.md) | [下一题: 80. Countries and Capitals](../80-countries-and-capitals/README.md) →
