[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-call-install-and-periodic-prefetch)

[]()[]()  
# 调用全部预加载
 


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
在EntryAbility.ets文件的onCreate中调用预加载实现类[PrefetchWrapper](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-prefetch-implementation-class#prefetchwrapper)的doPrefetch方法。应用安装后首次打开时，跳转应用详情页调用跳链安装预加载，跳转首页调用安装预加载；应用安装后非首次打开时，则调用周期性预加载。
    
```TypeScript
PrefetchWrapper.getInstance().doPrefetch();
```
