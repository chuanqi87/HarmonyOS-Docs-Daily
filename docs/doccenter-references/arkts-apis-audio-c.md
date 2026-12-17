[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-audio-c)

[]()[]()  
# Constants
 

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/4txsRdZ3RN6KQfOoVDZmEw/note_3.0-zh-cn.png) 
 
本模块首批接口从API version 7开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。
  

  


 | 名称  | 类型  | 只读  | 说明 
  
 | DEFAULT_VOLUME_GROUP_ID9+  | number  | 是  | 
默认音量组ID。
 
 系统能力： SystemCapability.Multimedia.Audio.Volume
  
 
 | DEFAULT_INTERRUPT_GROUP_ID9+  | number  | 是  | 
默认音频中断组ID。
 
 系统能力： SystemCapability.Multimedia.Audio.Interrupt
  
  
 
 
示例：
 
```ts
import { audio } from '@kit.AudioKit';

const defaultVolumeGroupId = audio.DEFAULT_VOLUME_GROUP_ID;
const defaultInterruptGroupId = audio.DEFAULT_INTERRUPT_GROUP_ID;
```
