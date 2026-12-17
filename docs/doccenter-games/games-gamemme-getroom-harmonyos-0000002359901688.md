[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-getroom-harmonyos-0000002359901688)

[]()[]()   
# 获取指定房间信息
   
    
进入语音房间后，您可通过获取指定房间信息，实现房间信息页面展示功能。如需实现定时刷新房间信息功能，可自行通过轮询调用接口实现。
    
     ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/3B5KnI0iQViMnlKWmpiI3g/note_3.0-zh-cn.png)      
      
获取指定房间信息时，范围语音房间不会返回房间内其他玩家的信息。
     
    
    
     []()[]()     
#### 前提条件
     
您已[加入房间](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-voice-joinroom-roomid-harmonyos-0000002393661673)。
    
    
     []()[]()     
#### 开发步骤
     
      调用[GameMediaEngine.getRoom](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-gamemediaengine-harmonyos-0000002392643485#section129432591757)方法获取指定房间信息。      
```screen
Room room = gameMediaEngine.getRoom(roomId);
```
