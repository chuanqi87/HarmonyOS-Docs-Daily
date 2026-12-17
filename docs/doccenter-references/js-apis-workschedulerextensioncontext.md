[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-workschedulerextensioncontext)

[]()[]()  
# WorkSchedulerExtensionContext (延迟任务调度回调上下文)
 

WorkSchedulerExtensionContext是WorkSchedulerExtensionAbility的上下文环境，继承自[ExtensionContext](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-extensioncontext)。
 
WorkSchedulerExtensionContext可直接作为WorkSchedulerExtension的上下文环境，提供允许访问特定于WorkSchedulerExtensionAbility的资源的能力。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/Gu8jsEPPR_OX-PR-1NscsA/note_3.0-zh-cn.png) 
 

- 
本模块首批接口从API version 10开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。
  

- 
本模块接口仅可在Stage模型下使用。
  

  

  
[]()[]()
#### 使用说明

通过WorkSchedulerExtensionAbility子类实例来获取。
 
```ts
import { WorkSchedulerExtensionAbility, workScheduler } from '@kit.BackgroundTasksKit';

class MyWorkSchedulerExtensionAbility extends WorkSchedulerExtensionAbility {
    onWorkStart(workInfo: workScheduler.WorkInfo) {
        let WorkSchedulerExtensionContext = this.context; // 获取WorkSchedulerExtensionContext
    }
}
```
 
  
[]()[]()
#### WorkSchedulerExtensionContext

WorkSchedulerExtensionContext是WorkSchedulerExtensionAbility的上下文环境。
 
系统能力： SystemCapability.ResourceSchedule.WorkScheduler
 
模型约束： 本模块接口仅可在Stage模型下使用。
