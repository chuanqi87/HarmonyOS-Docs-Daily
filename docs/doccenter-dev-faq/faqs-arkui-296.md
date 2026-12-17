[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-296)

[]()[]()  
# 如何清除输入框焦点
 

可以使用FocusController的[clearFocus](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-uicontext-focuscontroller#clearfocus12)方法来清除焦点并关闭软键盘，示例代码如下：
 
```typescript
this.getUIContext().getFocusController().clearFocus()
```
