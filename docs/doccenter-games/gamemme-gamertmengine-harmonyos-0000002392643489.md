[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-gamertmengine-harmonyos-0000002392643489)

[]()[]()  
# GameRtmEngine
 
 


 | 
Class Info
  
  
 | 
export class GameRtmEngine
 
游戏多媒体实时信令类。
  
  
 
 
[]()[]()
#### Method Summary
 


 | 
Qualifier and Type
   | 
Method Name and Description
  
  
 | 
static number
   | 
[init](#section366172114616)()
 
初始化实时信令特性。
  
  
 
 
 
[]()[]()
#### Methods

 
[]()[]()
#### [h2]init
 


 | 
Method
  
  
 | 
static init(): number
 
初始化实时信令特性。
  
  
 
 
Return 


 | 
Type
   | 
Description
  
  
 | 
number
   | 
初始化结果，具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)。
  
  
 
 
 
Sample Code
```screen
let rtmEngineCode = GameRtmEngine.init();
if (rtmEngineCode != HWPGMEError.SUCCESS) {
   this.logs.push(`init GameRtmEngine error, code = ` + rtmEngineCode);
   return;
}
```
