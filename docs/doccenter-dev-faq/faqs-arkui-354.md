[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-354)

[]()[]()  
# 如何在系统深色模式下使用getColorSync(resource)返回深色颜色值
 

目前有两种方案可供参考：
 

- 传递资源ID。
```typescript
this.getUIContext().getHostContext()?.resourceManager.getColorSync($r('app.color.xxx').id);
```
 

- 在配置了dark限定词目录的包的module.json5文件中添加配置。
```json
"metadata": [
  {
    "name": "ContextResourceConfigLoadFromParentTemp",
    "value": "true"
  }
],
```
