# 081 · 秘密の花園　BOSS

- 地图 ID：81
- 地图名：秘密の花園　BOSS
- 显示名：The Secret Garden
- 上级地图：59（南）
- 地图备注：==マップフォグpipo-fog020[0,0,40,255,1]==
- 事件数：10

> 文本来源：`original-data/bs1/mv-converted/`
> （[IsraelSGarcia/black-souls-database](https://github.com/IsraelSGarcia/black-souls-database)，
> 原版 BLACK SOULS 数据的英文翻译转换版）。

### 事件 1：EV001 (0, 0)

#### 第 1 页（触发：确定键；条件：开关 69 为 ON、开关 265 为 OFF）

*（调用公共事件 #32）*


### 事件 6：兎 (11, 8)

#### 第 1 页（触发：确定键；条件：变量 40 ≥ 4）

**兎騎士ルミラージ**
> 「Ooh, it's you! Perfect timing.  
>  Lend me a hand! Let's end this bastard!」

**兎騎士ルミラージ**
> 「No way I'll let the treasure fall  
>  into the hands of such scoundrel!」

- 选项：Kill L-Mi'raj ／ Kill both ／ Leave

- **▶ 分支「Kill L-Mi'raj」**

**兎騎士ルミラージ**
> 「Why…. I got so far……」

*（调用公共事件 #40）*

*（调用公共事件 #11）*

- **▶ 分支「Kill both」**

**兎騎士ルミラージ**
> 「Killing us both, you're a big deal……」

*（调用公共事件 #11）*

- **▶ 分支「Leave」**

#### 第 2 页（触发：确定键；条件：开关 170 为 ON、变量 40 ≥ 2）

**兎騎士ルミラージ**
> 「…You killed him? Bah, whatever.  
>  The scoundrel got what's coming, even if  
>  it's not me who delivered it.」

**兎騎士ルミラージ**
> 「There's a treasure down this path.  
>  I owe you one. Take it if you want.」

- 选项：Leave ／ Kill

- **▶ 分支「Leave」**

- **▶ 分支「Kill」**

**兎騎士ルミラージ**
> 「Why…. I got so far……」

*（调用公共事件 #40）*

*（调用公共事件 #11）*

#### 第 3 页（触发：确定键；条件：变量 40 ≥ 6）

**兎騎士ルミラージ**
> 「Asshole…fuhahaha….  
>  Fuhaha…hahahAHAHAHAHA!」

**兎騎士ルミラージ**
> 「The deed is done…haha….  
>  Really saved me here, and after getting so far…」

**兎騎士ルミラージ**
> 「This feels incredible. Who cares about the treasure  
>  anymore. You take it. My thanks. Don't be modest.」

**兎騎士ルミラージ**
> 「The treasure is just ahead.  
>  I owe you one.」

- 选项：Leave ／ Kill

- **▶ 分支「Leave」**

- **▶ 分支「Kill」**

**兎騎士ルミラージ**
> 「Why…. I got so far……」

*（调用公共事件 #40）*

*（调用公共事件 #11）*


### 事件 7：亀 (10, 8)

#### 第 1 页（触发：确定键；条件：变量 40 ≥ 4）

**亀騎士アダマン**
> 「H-he suddenly assaulted me with a blade in hand!  
>  Please, I need your help here!」

- 选项：Kill Adaman ／ Kill both ／ Leave

- **▶ 分支「Kill Adaman」**

**亀騎士アダマン**
> 「Guah……. So you're a madman too……」

*（调用公共事件 #40）*

*（调用公共事件 #11）*

- **▶ 分支「Kill both」**

**亀騎士アダマン**
> 「Hoho…splendid……」

*（调用公共事件 #11）*

- **▶ 分支「Leave」**

#### 第 2 页（触发：确定键；条件：开关 60 为 ON、变量 40 ≥ 2）

**亀騎士アダマン**
> 「Oh, it's you. Good to meet you again.  
>  At last I've reached my paradise.」

**亀騎士アダマン**
> 「There's a treasure sleeping here.  
>  Let us compete. Whoever finds it first shall  
>  be the victor.」

**亀騎士アダマン**
> 「If you do find it first, it's yours.  
>  What? I won't be following you.  
>  Let's take it easy.」

- 选项：Leave ／ Kill

- **▶ 分支「Leave」**

- **▶ 分支「Kill」**

**亀騎士アダマン**
> 「Guah……. So you're a madman too……」

*（调用公共事件 #40）*

*（调用公共事件 #11）*

#### 第 3 页（触发：确定键；条件：变量 40 ≥ 6）

**亀騎士アダマン**
> 「What cruel misunderstanding this was….  
>  At any rate, you saved me! I ought to  
>  show my gratitude to you.」

**亀騎士アダマン**
> 「Oh, that's right. There's a treasure here.  
>  It was what I came here seeking, but now  
>  I'll turn it over to you.」

**亀騎士アダマン**
> 「Be careful on your way.」

- 选项：Leave ／ Kill

- **▶ 分支「Leave」**

- **▶ 分支「Kill」**

**亀騎士アダマン**
> 「Guah……. So you're a madman too……」

*（调用公共事件 #40）*

*（调用公共事件 #11）*


### 事件 8：EV008 (19, 3)

#### 第 1 页（触发：自动执行；条件：变量 40 ≥ 4）

**兎騎士ルミラージ**
> 「DIE! You asshole!」

**亀騎士アダマン**
> 「Oh, it's you! P-please, aid me!」


### 事件 10：EV010 (7, 2)

#### 第 2 页（触发：玩家接触；条件：变量 40 ≥ 4）

**亀騎士アダマン**
> 「Where are you going!?  
>  Please, return and fight!」
