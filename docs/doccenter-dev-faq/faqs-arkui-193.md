[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-193)

[]()[]()  
# 应用如何设置隐藏顶部的状态栏
 

在UIAbility的onWindowStageCreate生命周期中，设置setWindowSystemBarEnable接口。
 
```ts
onWindowStageCreate(windowStage: window.WindowStage): void {
  windowStage.getMainWindowSync().setWindowSystemBarEnable([])
  // ...
}
```
 
参考链接
 
[窗口沉浸式](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/immersive-window-feature)
