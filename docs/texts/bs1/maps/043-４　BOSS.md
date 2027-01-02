# 043 · ４　BOSS

- 地图 ID：43
- 地图名：４　BOSS
- 显示名：Jacob's Disused Mine
- 上级地图：39（ヤーコプ廃坑）
- 地图备注：==マップフォグkurayami01[0,0,10,100,2]==
- 事件数：18

> 文本来源：`original-data/bs1/mv-converted/`
> （[IsraelSGarcia/black-souls-database](https://github.com/IsraelSGarcia/black-souls-database)，
> 原版 BLACK SOULS 数据的英文翻译转换版）。

### 事件 1：EV001 (0, 0)

#### 第 1 页（触发：确定键；条件：开关 69 为 ON、开关 247 为 OFF）

*（调用公共事件 #32）*


### 事件 3：EV003 (23, 36)

#### 第 1 页（触发：确定键；条件：无条件）

>   
> 　　　　　　　　　　　　　　　BONFIRE LIT

#### 第 2 页（触发：确定键；条件：独立开关 A 为 ON）

*（调用公共事件 #1）*


### 事件 13：敵 (18, 43)

#### 第 1 页（触发：事件接触；条件：无条件）

*（调用公共事件 #11）*


### 事件 14：EV014 (11, 36)

#### 第 1 页（触发：玩家接触；条件：无条件）

> Dense fog wraps the path……

- 选项：Traverse the white fog ／ Leave

- **▶ 分支「Traverse the white fog」**

*（调用公共事件 #40）*

- **▶ 分支「Leave」**


### 事件 15：EV015 (11, 35)

#### 第 1 页（触发：玩家接触；条件：无条件）

>   
> 　　　　　　　　　　　　　VICTORY ACHIEVED

*（调用公共事件 #11）*


### 事件 16：EV016 (21, 35)

#### 第 1 页（触发：确定键；条件：无条件）

**死にかけの戦士**
> 「Y-you…you there…!  
>  I beg you……help me…」

**死にかけの戦士**
> 「Toxic Butterfly got me, I can barely move….  
>  Can you bring me Antidote Herb and Medical Herb…?」

**死にかけの戦士**
> 「Please hurry……I feel the death coming…….  
>  cough…kha…」

#### 第 2 页（触发：确定键；条件：独立开关 A 为 ON）

**死にかけの戦士**
> 「Guh….　Did you bring Antidote Herb  
>  and Medical Herb?」

- 选项：Give him ／ Finish him off ／ Leave

- **▶ 分支「Give him」**

**死にかけの戦士**
> 「I, I'm saved….  
>  Haha, you're a good man.  
>  I wish you long and happy life.」

**死にかけの戦士**
> 「Please take this.  
>  My final reserve.」

**死にかけの戦士**
> 「You don't have it!  
>  Hurry, hurry and get them!」

**死にかけの戦士**
> 「Ah…. H-hey, sorry…I, I just….  
>  Please, don't abandon me here….  
>  I don't want to die just yet…」

**死にかけの戦士**
> 「You don't have it!  
>  Hurry, hurry and get them!」

**死にかけの戦士**
> 「Ah…. H-hey, sorry…I, I just….  
>  Please, don't abandon me here….  
>  I don't want to die just yet…」

- **▶ 分支「Finish him off」**

**死にかけの戦士**
> 「!?  
>  What are you…!」

*（调用公共事件 #55）*

**死にかけの戦士**
> 「Guh……」

*（调用公共事件 #40）*

- **▶ 分支「Leave」**

> 「I'll be waiting…. Please, don't abandon  
>  me here…. I don't want to die just yet…  
>  I have a reward for you…」

#### 第 3 页（触发：确定键；条件：开关 76 为 ON）

**死にかけの戦士**
> 「Didn't expect to find demonbeasts in a disused  
>  mine…. I guess they're everywhere now…」

**死にかけの戦士**
> 「I'll wait till I feel a bit better and say goodbye  
>  to this dark place. Hope we'll meet again.」

#### 第 4 页（触发：确定键；条件：开关 75 为 ON）

> Looks like insects devoured the corpse….


### 事件 17：敵 (21, 36)

#### 第 1 页（触发：事件接触；条件：开关 75 为 ON）

*（调用公共事件 #11）*


### 事件 18：EV018 (26, 43)

#### 第 1 页（触发：确定键；条件：无条件）

**ri-hu**
> 「Your choices carry weight.」

**ri-hu**
> 「Save or leave to die……  
>  Forgive or condemn forever……」

**ri-hu**
> 「Only you can choose after all.」
