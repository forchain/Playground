# 80. Countries and Capitals

> 难度与建议用时：Medium-2 20 mins

## 题目

平台提供三个接口：同步 `getCountry(index)`、异步 `getCapitalFromCountry(country)`、同步 `getPopulationFromCapital(capital)`。请按顺序查出指定索引对应的国家、首都和人口，并格式化为 `"{country}, {capital}, {population}"`。

三种结果路径：
- 正常路径：返回 `"国家, 首都, 人口"`。
- 索引无效（`getCountry` 返回 `None`）：返回 `No country found at ind = {index}`。
- 国家无首都（`getCapitalFromCountry` 抛异常）：返回 `No capital found for country at ind = {index}`。

样例：索引 `0` 输出 `India, New Delhi, 120`；索引 `1` 输出 `USA, Washington DC, 80`；索引 `2` 输出无首都提示；索引 `10000` 输出无国家提示。

## 直观理解

把三个平台调用看成一条「信息流水线」：先凭索引拿到国家名片，再凭名片去异步查询首都，最后凭首都查询人口。整条链路有两个可能断点——名片不存在，或首都查不到——断在哪一步就返回哪一步的提示。

## 关键观察

1. **调用顺序是固定的**：必须先有 `country` 才能查 `capital`，必须有 `capital` 才能查 `population`，三者是严格的顺序依赖，无法并行。
2. **错误状态由调用结果决定**：国家缺失通过 `None` 表达，首都缺失通过异常表达，两种失败互斥且覆盖全部异常路径。
3. **除等待异步结果外无复杂计算**：本题核心是三阶段数据拼装，不是数值算法。

## 算法步骤

1. 调用 `getCountry(country_index)` 得到 `country`。
2. 若 `country is None`，立即返回 `No country found at ind = {country_index}`。
3. 否则 `await getCapitalFromCountry(country)` 得到 `capital`；若抛出异常，返回 `No capital found for country at ind = {country_index}`。
4. 调用 `getPopulationFromCapital(capital)` 得到 `population`。
5. 返回格式化字符串 `"{country}, {capital}, {population}"`。

## 举例走一遍

输入 `country_index = 1`：
- `getCountry(1)` 返回 `"USA"`，不为 `None`，继续。
- `await getCapitalFromCountry("USA")` 返回 `"Washington DC"`，无异常。
- `getPopulationFromCapital("Washington DC")` 返回 `80`。
- 拼接结果：`"USA, Washington DC, 80"`。

输入 `country_index = 2`：
- `getCountry(2)` 返回 `"countryA"`。
- `await getCapitalFromCountry("countryA")` 抛异常，直接返回 `"No capital found for country at ind = 2"`。

## 复杂度推导

- 每次调用只执行常数次平台函数，且均为顺序调用，因此**时间复杂度为 O(1)**（不计外部接口自身的耗时）。
- 只保存了 `country`、`capital`、`population` 三个标量，因此**额外空间复杂度为 O(1)**。

## 替代方案与权衡

- **并行查询**：`capital` 依赖 `country`，`population` 依赖 `capital`，依赖链严格串行，无法并行化。
- **提前返回 vs 嵌套 if-else**：使用 `if country is None` 提前返回让正常路径保持左对齐，可读性更好；嵌套结构反而会增加缩进层级。

## 代码与测试

实现见 `solution.py`，可执行样例见 `test_solution.py`。本地运行：

```bash
python3 -m unittest -v
```

---

← [上一题: 79. Countries and States](../79-countries-and-states/README.md) | [下一题: 81. Salary Days Off](../81-salary-days-off/README.md) →
