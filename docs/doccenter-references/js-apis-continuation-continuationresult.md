[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-continuation-continuationresult)

[]()[]()   
# ContinuationResult
   
    
流转管理入口返回的设备信息。
    
     ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/P0aRlpJoSWG4j7jpkA9xEA/note_3.0-zh-cn.png)      
      
本模块首批接口从API version 8开始支持，从API version 22开始废弃，建议使用[分布式设备管理](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager)替代。
      
本模块接口仅可在Stage模型下使用。
     
    
    
     []()[]()     
#### ContinuationResult(deprecated)
     
ContinuationManager的[on](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-continuation-continuationmanager#continuationmanagerondeviceselecteddeprecated)接口返回此对象表示流转管理入口返回的设备信息。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/PYbqcM5iSrWcf9L5c_Re2A/note_3.0-zh-cn.png)       
       
从API version 22开始废弃，建议使用[DeviceBasicInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributeddevicemanager#devicebasicinfo)代替。
      
     
     
元服务API： 从API version 11开始，该接口支持在元服务中使用。
     
模型约束：此接口仅可在Stage模型下使用。
     
系统能力：以下各项对应的系统能力均为SystemCapability.Ability.DistributedAbilityManager
     
      
               
          | 名称          | 类型          | 只读          | 可选          | 说明        
                      
          | id          | string          | 否          | 否          | 表示设备标识。        
        
          | type          | string          | 否          | 否          | 表示设备类型。        
        
          | name          | string          | 否          | 否          | 表示设备名称。
