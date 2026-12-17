[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-xcomponent)

[]()[]()   
# XComponent组件错误码
   
    
     ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/FbqSb6vITdS_3r_QDMGc6g/note_3.0-zh-cn.png)      
      
以下仅介绍本模块特有错误码，通用错误码请参考[通用错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal)。
     
    
    
     []()[]()     
#### 103501 XComponent无效状态
     
错误信息
     
当前XComponent处于无效状态，方法调用失败。
     
错误描述
     
当前XComponent处于无效状态，方法调用失败。
     
可能原因
     
调用XComponent相关方法时，XComponent尚未完成初始化或持有的Surface已被销毁或释放，导致当前处于无效状态。
     
处理步骤
     
      
- 确认XComponent已完成加载并初始化完成后再调用相关方法。
      
- 检查XComponent持有的Surface是否已被销毁或释放，若已失效请重新创建XComponent实例后再调用。
