[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-switchroom-harmonyos-0000002360061564)

[]()[]()   
# 切换房间
   
    
玩家处于多房间状态下时，可通过切换语音房间实现进入不同房间发言。
    
     ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/eiqRSPZdTn6sj0mnI7e9JQ/note_3.0-zh-cn.png)      
      
在房间A中，一个玩家无论是否具备发送语音的能力，当该玩家由房间A切换至其他房间后，其在房间A中则仅具备接收语音的能力。当玩家由其他房间切换回房间A后，则其恢复在原房间A中的语音能力。
     
    
    
     []()[]()     
#### 前提条件
     
您至少已[加入](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-voice-joinroom-roomid-harmonyos-0000002393661673)两个房间。
    
    
     []()[]()     
#### 开发步骤
     
      
- 调用[GameMediaEngine.switchRoom](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-gamemediaengine-harmonyos-0000002392643485#section152623252033)方法切换到指定房间。       
```screen
gameMediaEngine.switchRoom(roomId); // roomId:房间ID
```

      
- 当玩家切换房间时，可在EventHandler接口的[onSwitchRoom](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-eventhandler-harmonyos-0000002392723353#section551190174014)方法中实现相关回调处理。       
```screen
onSwitchRoom(roomId: string, code: number, msg: string) {
  console.log('onSwitchRoom : code=' + code + ', msg=' + msg + ', roomId = ' + roomId);
}
```
