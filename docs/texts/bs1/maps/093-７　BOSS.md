# 093 · ７　BOSS

- 地图 ID：93
- 地图名：７　BOSS
- 显示名：Queen's Chamber
- 上级地图：88（ロストエンパイア）
- 地图备注：==マップフォグfog[-5,2,10,90,0]==
- 事件数：24

> 文本来源：`original-data/bs1/mv-converted/`
> （[IsraelSGarcia/black-souls-database](https://github.com/IsraelSGarcia/black-souls-database)，
> 原版 BLACK SOULS 数据的英文翻译转换版）。

### 事件 1：EV001 (0, 0)

#### 第 1 页（触发：确定键；条件：开关 69 为 ON、开关 277 为 OFF）

*（调用公共事件 #32）*


### 事件 7：EV007 (14, 7)

#### 第 1 页（触发：确定键；条件：无条件）

**sin**
> 「Undead…….  
>  You overcame every trial on your path  
>  and arrived into my throne room.」

**sin**
> 「I'm demonic princess Cinderella….  
>  The queen of the Lost Empire.」

**sin**
> 「The fog spreading from here will steal the  
>  souls of all living things in the world,  
>  turning them.  
> 　…But that is only the first step.」

**sin**
> 「This world is built on an unnatural inequality.  
>  Poor and weak are born to be at the mercy  
>  of rich and powerful, who live free.」

**sin**
> 「I will change that……. And if some will  
>  suffer from my reforms, so be it. There  
>  can be no progress without sacrifice.」

**sin**
> 「Undead.  
>  Have you understood me, or maybe not?」

**sin**
> 「You've worked very hard to get here.  
>  ……But this is the end.」

*（调用公共事件 #40）*

*（调用公共事件 #191）*

*（调用公共事件 #138）*

*（调用公共事件 #11）*

*（调用公共事件 #40）*

*（调用公共事件 #191）*

*（调用公共事件 #138）*

*（调用公共事件 #11）*

#### 第 2 页（触发：确定键；条件：变量 6 ≥ 4）

**sin**
> 「Peculiar……. This appearance.  
>  My son, Izu, is that you?」

**sin**
> 「Fufu. Mother will not be scolding you  
>  for running away. No, I'm really happy  
>  that you returned to me, Izu.」

**sin**
> 「Now…enter a covenant with mother and  
>  let's step into the new world together.」

- 选项：Enter covenant ／ Kill ／ Leave

- **▶ 分支「Enter covenant」**

*（调用公共事件 #221）*

**sin**
> 「Didn't it feel very, very nice, covenant  
>  with mother? If it's you, my beloved son,  
>  I don't mind spoiling you as much as you  
>  want…♪」

- **▶ 分支「Kill」**

*（调用公共事件 #40）*

*（调用公共事件 #191）*

*（调用公共事件 #11）*

*（调用公共事件 #40）*

*（调用公共事件 #191）*

*（调用公共事件 #11）*

- **▶ 分支「Leave」**

**sin**
> 「…Don't make mother wait too much.」

#### 第 3 页（触发：确定键；条件：开关 553 为 ON、变量 6 ≥ 4）

**sin**
> 「You don't need to worry about the bell  
>  anymore. I've obtained the eternal,  
>  absolute magic.」

**sin**
> 「Fairy Godmother…….  
>  I ought to thank her.」

- 选项：Make love ／ Kill ／ Leave

- **▶ 分支「Make love」**

**sin**
> 「You want to make love with mother……?」

**sin**
> 「Fufu…….  
>  I have no reason to refuse.」

*（调用公共事件 #221）*

**sin**
> 「Love is a wonderful emotion.  
>  But you shouldn't drown in it,  
>  like Little Mermaid did.」

- **▶ 分支「Kill」**

**sin**
> 「Rejecting you mother…….  
>  Then you're no son of mine.」

**sin**
> 「I see now…….  
>  I was caught in a web of lies……」

**sin**
> 「Master of creation…….  
>  I wish to meet you again……」

*（调用公共事件 #40）*

*（调用公共事件 #191）*

*（调用公共事件 #11）*

**sin**
> 「I see now…….  
>  I was caught in a web of lies……」

**sin**
> 「Master of creation…….  
>  I wish to meet you again……」

*（调用公共事件 #40）*

*（调用公共事件 #191）*

*（调用公共事件 #11）*

- **▶ 分支「Leave」**

**sin**
> 「My darling son….  
>  Mother will always be waiting for  
>  your return.」

#### 第 4 页（触发：确定键；条件：开关 180 为 ON）

> The fog has gathered.

- 选项：Touch it yourself ／ Touch it together with someone ／ Leave

- **▶ 分支「Touch it yourself」**

- **▶ 分支「Touch it together with someone」**

*（调用公共事件 #243）*

- **▶ 分支「Leave」**


### 事件 8：EV8 (14, 13)

#### 第 1 页（触发：玩家接触；条件：无条件）

>   
> 　　　　　　　　　　　　　VICTORY ACHIEVED

*（调用公共事件 #11）*


### 事件 12：EV012 (14, 14)

#### 第 1 页（触发：玩家接触；条件：无条件）

> Dense fog wraps the path……

- 选项：Traverse the white fog ／ Leave

- **▶ 分支「Traverse the white fog」**

*（调用公共事件 #40）*

- **▶ 分支「Leave」**
