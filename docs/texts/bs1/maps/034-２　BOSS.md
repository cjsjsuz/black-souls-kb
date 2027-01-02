# 034 · ２　BOSS

- 地图 ID：34
- 地图名：２　BOSS
- 显示名：Fort Ivern
- 上级地图：9（アイバーン砦）
- 地图备注：==マップフォグfog[-5,2,10,90,0]==
- 事件数：39

> 文本来源：`original-data/bs1/mv-converted/`
> （[IsraelSGarcia/black-souls-database](https://github.com/IsraelSGarcia/black-souls-database)，
> 原版 BLACK SOULS 数据的英文翻译转换版）。

### 事件 1：EV001 (0, 0)

#### 第 1 页（触发：确定键；条件：开关 69 为 ON、开关 238 为 OFF）

*（调用公共事件 #32）*


### 事件 19：EV019 (10, 3)

#### 第 1 页（触发：玩家接触；条件：无条件）

> The gate is blocked by a barrier….


### 事件 24：EV024 (10, 10)

#### 第 1 页（触发：确定键；条件：无条件）

>   
> 　　　　　　　　　　　　　　　BONFIRE LIT

#### 第 2 页（触发：确定键；条件：独立开关 A 为 ON）

*（调用公共事件 #1）*


### 事件 25：EV025 (10, 8)

#### 第 1 页（触发：确定键；条件：无条件）

> Slay the four princesses.  
> Or be bound by covenant.

#### 第 2 页（触发：确定键；条件：变量 34 ≥ 4）

> The time has come.  
> You're cordially invited into the Lost Empire.


### 事件 32：ラ・ベル (10, 23)

#### 第 1 页（触发：自动执行；条件：无条件）

**beru**
> 「Filthy undead…? Your kind isn't welcome  
>  at lady Cinderella's ball…」

**beru**
> 「Undead are not alive, you can't be  
>  dancing with demonbeasts.」

>   
> 　　　　　　　　　　　　　VICTORY ACHIEVED

*（调用公共事件 #11）*

#### 第 2 页（触发：自动执行；条件：独立开关 A 为 ON）

>   
> 　　　　　　　　　　　　　VICTORY ACHIEVED

*（调用公共事件 #11）*


### 事件 39：EV039 (11, 4)

#### 第 1 页（触发：确定键；条件：变量 34 ≥ 4）

**ri-hu**
> 「\n[1]…….  
>  Just don't be unreasonable, alright?」

**ri-hu**
> 「I'll always be by your side,  
>  no matter what…」

**ri-hu**
> 「Amazing, isn't it…. That we got here.  
>  When we just began, I was wondering,  
>  will your spirit break on the way?」

**ri-hu**
> 「But you, \n[1]…  
>  Maybe you can defeat the final princess.」

**ri-hu**
> 「…….  
>  My mother gave a dreaming ash-haired girl  
>  magic……gave far too much of it.」

**ri-hu**
> 「Holding vast power, the ash-clad princess  
>  chose to rule the country. Even though the  
>  dream was meant to end when the bell rang  
>  twelve.」

**ri-hu**
> 「The pumpkin carriage attacked the country,  
>  the glass shoes broke into tiny pieces.  
>  And then the fog came, spelling doom for  
>  all that was left.」

**ri-hu**
> 「To atone for her sins, mother vanished.  
>  Really……she's too irresponsible, wasn't  
>  she?」

**ri-hu**
> 「Hey…\n[1].  
>  Let's defeat Cinderella together…….  
>  No, I shouldn't say that…….  
>  It's up to you to decide what to do.」

**ri-hu**
> 「Cinderella's power is beyond measure now.  
>  It would be amazing if you defeated her…  
>  but if you lose…you may end up enslaved……」

**ri-hu**
> 「So…it's fine to run away, you know?  
>  After all even I……」

**ri-hu**
> 「Want to be with \n[1], more and more……」

#### 第 2 页（触发：确定键；条件：独立开关 A 为 ON）

**ri-hu**
> 「You'll go, no matter what….  
>  I understand. Then will you take this?」

**ri-hu**
> 「My charm. You're not allowed to lose it,  
>  got it? Cherish it…♪」

#### 第 3 页（触发：确定键；条件：独立开关 B 为 ON）

**ri-hu**
> 「\n[1]…….  
>  Just don't be unreasonable, alright?」

**ri-hu**
> 「I'll always be by your side,  
>  no matter what…」

**ri-hu**
> 「Huh?  
>  You've lost my charm?  
>  Oh well, can't be helped……」

**ri-hu**
> 「Here♪ Don't lose this one, alright?」
