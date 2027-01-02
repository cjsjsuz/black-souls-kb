# 075 · ２　BOSS

- 地图 ID：75
- 地图名：２　BOSS
- 显示名：Skeleton Maze
- 上级地图：69（骸骨迷宮）
- 地图备注：==マップフォグkurayami01[0,0,10,100,2]==
- 事件数：21

> 文本来源：`original-data/bs1/mv-converted/`
> （[IsraelSGarcia/black-souls-database](https://github.com/IsraelSGarcia/black-souls-database)，
> 原版 BLACK SOULS 数据的英文翻译转换版）。

### 事件 1：EV001 (0, 0)

#### 第 1 页（触发：确定键；条件：开关 69 为 ON、开关 257 为 OFF）

*（调用公共事件 #32）*


### 事件 4：EV004 (6, 44)

#### 第 1 页（触发：确定键；条件：无条件）

>   
> 　　　　　　　　　　　　　　　BONFIRE LIT

#### 第 2 页（触发：确定键；条件：独立开关 A 为 ON）

*（调用公共事件 #1）*


### 事件 5：敵 (28, 58)

#### 第 1 页（触发：事件接触；条件：无条件）

*（调用公共事件 #11）*


### 事件 6：敵 (9, 61)

#### 第 1 页（触发：事件接触；条件：无条件）

*（调用公共事件 #11）*


### 事件 7：敵 (13, 58)

#### 第 1 页（触发：事件接触；条件：无条件）

*（调用公共事件 #11）*


### 事件 8：敵 (15, 48)

#### 第 1 页（触发：事件接触；条件：无条件）

*（调用公共事件 #11）*


### 事件 9：敵 (18, 25)

#### 第 1 页（触发：事件接触；条件：无条件）

*（调用公共事件 #11）*


### 事件 10：敵 (29, 35)

#### 第 1 页（触发：事件接触；条件：无条件）

*（调用公共事件 #11）*


### 事件 15：EV015 (20, 62)

#### 第 1 页（触发：玩家接触；条件：无条件）

> Dense fog wraps the path……

- 选项：Traverse the white fog ／ Leave

- **▶ 分支「Traverse the white fog」**

*（调用公共事件 #40）*

- **▶ 分支「Leave」**


### 事件 17：敵 (22, 3)

#### 第 1 页（触发：事件接触；条件：开关 53 为 ON）

*（调用公共事件 #40）*

*（调用公共事件 #12）*

*（调用公共事件 #11）*


### 事件 18：EV018 (22, 7)

#### 第 1 页（触发：玩家接触；条件：开关 53 为 ON）

> Dense fog wraps the path……

- 选项：Traverse the white fog ／ Leave

- **▶ 分支「Traverse the white fog」**

*（调用公共事件 #40）*

- **▶ 分支「Leave」**


### 事件 19：EV019 (5, 43)

#### 第 1 页（触发：确定键；条件：无条件）

**ri-hu**
> 「Are you constantly thinking of how to survive?  
>  A hint to the answer is in me, get it?♪」
