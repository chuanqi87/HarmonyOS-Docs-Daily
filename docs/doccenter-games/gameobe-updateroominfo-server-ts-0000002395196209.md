[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-updateroominfo-server-ts-0000002395196209)

[]()[]()  
# UpdateRoomInfo
 
 


 | 
Interface Info
  
  
 | 
export interface UpdateRoomInfo
 
可更新的房间信息。
  
  
 
 
[]()[]()
#### Property Summary

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/D8uhFwsFQ9uGL8oP6Pkv_w/note_3.0-zh-cn.png) 

以下字段均为非必填字段，为空时则不修改该项属性。
 

  


 | 
Name
   | 
Type
   | 
Mandatory/Optional
   | 
Description
  
  
 | 
ownerId
   | 
string
   | 
Optional
   | 
房间房主ID。
  
 
 | 
isPrivate
   | 
number
   | 
Optional
   | 
房间是否私有。
 

- 0：公开

- 1：私有

  
 
 | 
customRoomProperties
   | 
string
   | 
Optional
   | 
自定义的房间属性。
  
 
 | 
isLock
   | 
number
   | 
Optional
   | 
房间是否锁定，锁定状态不允许加入房间。
 

- 0：非锁定

- 1：锁定

  
 
 | 
roomName
   | 
string
   | 
Optional
   | 
房间名称。
  
 
 | 
roomType
   | 
string
   | 
Optional
   | 
房间类型。
