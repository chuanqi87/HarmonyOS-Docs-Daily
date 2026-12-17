[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-call-chain-install-prefetch)

[]()[]()   
# 调用跳链安装预加载
   
    
     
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
在EntryAbility.ets文件的onCreate中调用预加载实现类[PrefetchWrapper](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-prefetch-implementation-class#prefetchwrapper)的doLinkPrefetch方法。方法内部会先调用[popDeferredLink](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/applinking-deferredlink-api#popdeferredlink)接口获取延迟链接，再调用[getPrefetchResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/cloudfoundation-cloudresprefetch#getprefetchresult)获取跳链安装预加载缓存数据。
      
       ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/Be74EeeJRgaV2I3-PY1bZA/note_3.0-zh-cn.png)        
        
跳链安装预加载缓存的是应用详情页数据，仅允许调用一次，被调用后将被销毁。
       
      
      
```TypeScript
PrefetchWrapper.getInstance().doLinkPrefetch();
```
