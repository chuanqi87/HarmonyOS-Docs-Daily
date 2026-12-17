[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-click)

[]()[]()  
# 点击控制
 

用于根据交互需求设置组件是否可以响应点击事件、触摸事件等手指交互事件，满足不同场景下对组件交互响应的控制需求。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/J0IN4iiXRx6578hQbEH_ig/note_3.0-zh-cn.png) 
 
 本模块首批接口从API version 7开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。
  

  
[]()[]()
#### touchable(deprecated)

touchable(value: boolean): T
 
设置当前组件的交互响应能力。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/Da1HYwbyTRCAAGeo8t-3eA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[hitTestBehavior](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-hit-test-behavior#hittestbehavior)替代。
  

 
系统能力： SystemCapability.ArkUI.ArkUI.Full
 
参数：
  


 | 参数名  | 类型  | 必填  | 说明 
  
 | value  | boolean  | 是  | 
设置当前组件是否可以响应点击事件、触摸事件等手指交互事件。
 
默认值：true，可以响应交互事件。设置为false时，不可以响应交互事件。
  
  
 
 
返回值：
  


 | 类型  | 说明 
  
 | T  | 返回当前组件。 
  
 
 
  
[]()[]()
#### 示例

```ts
// xxx.ets
@Entry
@Component
struct TouchableExample {
  @State text1: string = '';
  @State text2: string = '';

  build() {
    Stack() {
      Rect()
        .fill(Color.Gray).width(150).height(150)
        .onClick(() => {
          console.info(this.text1 = 'Rect Clicked');
        })
        .overlay(this.text1, { align: Alignment.Bottom, offset: { x: 0, y: 20 } })
      Ellipse()
        .fill(Color.Pink).width(150).height(80)
        .touchable(false) // 点击Ellipse区域，不会打印 “Ellipse Clicked”
        .onClick(() => {
          console.info(this.text2 = 'Ellipse Clicked');
        })
        .overlay(this.text2, { align: Alignment.Bottom, offset: { x: 0, y: 20 } })
    }.margin(100);
  }
}
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/0wIbYW5DSwGzBntSR8uAsg/zh-cn_image_0000002821759371.gif)
