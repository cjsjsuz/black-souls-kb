# 021 · ３　BOSS

- 地图 ID：21
- 地图名：３　BOSS
- 显示名：Witch's House
- 上级地图：18（捨てられの森）
- 地图备注：==マップフォグ004-Shade02[2,1,2,50,0]==
- 事件数：15

> 文本来源：`original-data/bs1/mv-converted/`
> （[IsraelSGarcia/black-souls-database](https://github.com/IsraelSGarcia/black-souls-database)，
> 原版 BLACK SOULS 数据的英文翻译转换版）。

### 事件 1：EV001 (0, 0)

#### 第 1 页（触发：确定键；条件：开关 69 为 ON、开关 490 为 OFF）

*（调用公共事件 #32）*


### 事件 7：EV007 (14, 7)

#### 第 1 页（触发：玩家接触；条件：无条件）

> It's locked….


### 事件 11：EV011 (16, 8)

#### 第 1 页（触发：确定键；条件：无条件）

**ri-hu**
> 「Every single locked door can be opened with  
>  a Master Key, all of them.」

**ri-hu**
> 「Abuse it all you want, nihihi♪」


### 事件 12：EV012 (21, 25)

#### 第 1 页（触发：确定键；条件：变量 65 ≥ 3）

**罪背負いのヴィルト**
> 「Dammit…I must do it……. If I waste any more  
>  time…if I don't gather determination……」

**罪背負いのヴィルト**
> 「W-what the……who are you……?  
>  Are you, are you of the Black Trial……!?」

- 选项：Kill ／ Leave

- **▶ 分支「Kill」**

**罪背負いのヴィルト**
> 「Gh,aah…….  
> 　Han…sel…gre……te………」

*（调用公共事件 #40）*

*（调用公共事件 #11）*

- **▶ 分支「Leave」**

**罪背負いのヴィルト**
> 「Oh, so you aren't……?  
>  You'd be better off ignoring me then.」

#### 第 2 页（触发：确定键；条件：变量 65 ≥ 3、独立开关 A 为 ON）

**罪背負いのヴィルト**
> 「You're still here?  
>  Hm……wait, I have a good idea.」

**罪背負いのヴィルト**
> 「Hey, you! Cooperate with me!  
>  It won't be a bad deal, promise.」

**罪背負いのヴィルト**
> 「These children, Hansel and Gretel, they are  
>  my family. You saw them too, right? At this  
>  rate they'll turn into demonbeasts soon.」

**罪背負いのヴィルト**
> 「I've gathered Souls somehow to save the children……  
>  but, uh, I'm not prepared.」

**罪背負いのヴィルト**
> 「I want to feed Souls to them!  
>  But I'm too nervous, I……can't gather courage.」

**罪背負いのヴィルト**
> 「You understand, right?  
>  I need that……medicine.  
>  With it I'll be a fine hero.」

**罪背負いのヴィルト**
> 「There's a girl named Elma living in  
>  the Rotten Burg beyond the Sewers.  
>  Can I ask you to buy the medicine from her?」

**罪背負いのヴィルト**
> 「Here's the advance pay and a small reward.」

#### 第 3 页（触发：确定键；条件：变量 65 ≥ 3、独立开关 B 为 ON）

**罪背負いのヴィルト**
> 「Have you bought the medicine?」

- 选项：Give him the medicine ／ Kill ／ Leave

- **▶ 分支「Give him the medicine」**

**罪背負いのヴィルト**
> 「Ooh, thank you, thank you!  
>  You truly are a good man! Well, no point  
>  delaying it, I'll drink it at once.」

**罪背負いのヴィルト**
> 「Haaa…….  
>  Incredible, I feel like I can do anything now.」

**罪背負いのヴィルト**
> 「Ah, now's not the time to dawdle.  
>  We must share the Souls with the children.」

**罪背負いのヴィルト**
> 「Hey now…….  
>  It's bad to lie.」

- **▶ 分支「Kill」**

**罪背負いのヴィルト**
> 「Gh,aah…….  
> 　Han…sel…gre……te………」

*（调用公共事件 #40）*

*（调用公共事件 #11）*

- **▶ 分支「Leave」**

**罪背負いのヴィルト**
> 「Ahahahahaha!!  
>  No-no-no, don't worry, go at your own pace!」


### 事件 14：EV014 (18, 25)

#### 第 1 页（触发：确定键；条件：开关 551 为 ON）

**ri-hu**
> 「Humans are mysterious.  
>  Without batting an eye they kill and die.  
>  Why?」

**ri-hu**
> 「If you commit sins, the Black Trial will  
>  come to punish you. That's just how it is.」

**ri-hu**
> 「If the two were born into a prosperous house,  
>  if the two were raised with love, maybe then  
>  this tale would've had a happier end.」

**ri-hu**
> 「But that didn't happen.  
>  And so it didn't happen.」

**ri-hu**
> 「That's it.  
>  Their tale ended here, \n[1].」


### 事件 15：EV015 (17, 25)

#### 第 1 页（触发：玩家接触；条件：开关 388 为 ON）

> Dense fog wraps the path……

- 选项：Traverse the white fog ／ Leave

- **▶ 分支「Traverse the white fog」**

*（调用公共事件 #40）*

- **▶ 分支「Leave」**

#### 第 2 页（触发：玩家接触；条件：持有道具 53）

> Dense fog wraps the path……

- 选项：Traverse the white fog ／ Leave

- **▶ 分支「Traverse the white fog」**

*（调用公共事件 #40）*

- **▶ 分支「Leave」**
