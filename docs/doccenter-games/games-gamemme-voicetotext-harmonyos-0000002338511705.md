[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-voicetotext-harmonyos-0000002338511705)

[]()[]()   
# HarmonyOS 5.0及以上
   
    
     []()[]()     
#### 前提条件
     
      
- 您已[开启语音转文本功能](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-console-servicemanagement-0000002338391901#section157881245131518)。
      
- 您已[集成游戏多媒体基础SDK和语音消息模块](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-integratingsdk-harmonyos-0000002304632332#ZH-CN_TOPIC_0000002382173737__zh-cn_topic_0000001717945166_li16904125719267)。
      
- 您已[创建游戏多媒体实例](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-engine-harmonyos-0000002304472616#section1093713161034)。
      
- 您已[开通机器学习服务](https://developer.huawei.com/consumer/cn/doc/hiai-Guides/config-agc-harmonyos-0000001245919249#section13396143595911)。
     
    
    
     []()[]()     
#### 开发步骤
     
      
- 实例化[VoiceParam](https://developer.huawei.com/consumer/cn/doc/doccenter-games/voiceparam-harmonyos-0000002392643585)对象，构造语音转文本的必要参数。       
```screen
let voiceParam: VoiceParam = {
  languageCode: 'zh'
};
```

      
- 调用[GameMediaEngine.startRecordAudioToText](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-gamemediaengine-harmonyos-0000002392643485#section136231037195510)方法开始录音。       
        ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/k7se7b_nRDaFwdEq-FTJVQ/note_3.0-zh-cn.png)         
         
录入语音的时间最长10s，超过10s将自动结束录音。
        
       
       
```screen
gameMediaEngine.startRecordAudioToText(voiceParam);
```

      
- 调用[GameMediaEngine.stopRecordAudioToText](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-gamemediaengine-harmonyos-0000002392643485#section1610815395556)方法停止录音，语音内容将自动转写成文本内容。       
        ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/tpDxpaBMTr24bVbnsgPyYQ/note_3.0-zh-cn.png)         
         
如果录入的语音无实质内容，则将会导致语音转文本失败。
        
       
       
```screen
gameMediaEngine.stopRecordAudioToText();
```

      
- 当转写文本完成时，可在EventHandler接口的[onVoiceToText](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-eventhandler-harmonyos-0000002392723353#section89281254516)方法中实现该事件的回调处理。       
```screen
onVoiceToText(text: string, code: number, msg: string) {
   console.log('onVoiceToText : text=' + text + ', code=' + code + ', reason=' + msg);
}
```
