[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-575)

[]()[]()  
# ImageSpan使用场景
 

[]()[]()
#### 问题现象

如何实现下图中的追加评论效果？
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/q0ktzGYZQQerAI8Tl0qFcQ/zh-cn_image_0000002658791437.png)
 
 
[]()[]()
#### 效果预览

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/Y-ZRks9oRlmis7fpCoeelg/zh-cn_image_0000002628552050.gif)
 
 
[]()[]()
#### 背景知识


- [Span](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-span)：作为Text、ContainerSpan组件的子组件，用于显示行内文本的组件。

- [ImageSpan](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-imagespan)：Text、ContainerSpan组件的子组件，用于显示行内图片。

 
 
[]()[]()
#### 解决方案

将图片换成镂空图，ImageSpan使用margin属性调整位置。
 
```screen
@Entry
@Component
struct ImageSpanExample {
  content: string = '到了绿湖底部，面上神色一动。';

  build() {
    Column() {
      Text() {
        Span("\n" + this.content)
          .fontSize(20)
        Span('  11  ')
        ImageSpan($r('app.media.startIcon'))  // 需开发者换成镂空的图
          .width('26vp')
          .height('26vp')
          .margin({ left: -27, bottom: -2 })
      }
    }
    .width('100%')
    .height('100%')
  }
}
```
