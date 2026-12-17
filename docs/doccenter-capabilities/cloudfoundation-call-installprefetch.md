[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-call-installprefetch)

[]()[]()   
# 调用安装预加载
   
    
     
-       
导入相关模块。
      
```TypeScript
import { GlobalContext } from '../common/GlobalContext';
import { AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';
import { PrefetchWrapper } from '../PrefetchUtil/PrefetchWrapper';
```
     
     
-       
初始化全局上下文。
      
```TypeScript
// 初始化全局上下文
GlobalContext.initContext(this.context);
```
     
     
-       
在EntryAbility.ets文件的onCreate中调用预加载实现类[PrefetchWrapper](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-prefetch-implementation-class#prefetchwrapper)的doInstallPrefetch方法。方法内部会调用[getPrefetchResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/cloudfoundation-cloudresprefetch#getprefetchresult)获取安装预加载缓存数据。
      
       ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/DV9FJXUrS-CQ95OzzHMhZg/note_3.0-zh-cn.png)        
        
         
-           
安装预加载缓存数据，仅允许调用一次，被调用后将被销毁。
         
         
-           
应用安装开始时，系统会拉取安装预加载云侧数据并缓存到本地。
         
        
       
      
      
```TypeScript
PrefetchWrapper.getInstance().doInstallPrefetch();
```
      
       ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/RbtFskC2QT6JJnQO7aQYdw/note_3.0-zh-cn.png)        
        
调用安装预加载过程中，可参考[FAQ](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-faq-5)定位预加载问题。
