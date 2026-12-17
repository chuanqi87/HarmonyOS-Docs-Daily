[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/arkui-kit-faq-0010)

[]()[]()  
# bindPopup弹窗常见问题
 

Q：bindPopup弹窗如何自定义圆角位置？如只设置底部或者顶部圆角？
 
A：设置气泡的背景popupColor为透明色，再通过设置气泡内的最外层组件的圆角样式，以在视觉上实现气泡自定义圆角位置的效果。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/bEyAG2pvQ3GqWFKFUad6rg/notice_3.0-zh-cn.png) 

设置popupColor为透明色时一定要设置backgroundBlurStyle字段为BlurStyle.NONE。
 

 
示例如下：只设置气泡弹窗的左上和右下圆角。
 
```screen
@Entry
@Component
struct BindPopupDemo {
  @State customPopup: boolean = false; // 定义变量控制弹窗显示

  // popup构造器定义弹框内容
  @Builder
  popupBuilder() {
    Column({ space: 2 }) {
      Text('Popup').margin({ top: 16, bottom: 16 });
    }
    .justifyContent(FlexAlign.SpaceAround)
    .borderRadius({ topLeft: 16, bottomRight: 16 }) // 设置Column左上和右下圆角
    .width(100)
    .borderWidth(1);
  }

  build() {
    Column() {
      Button('click')
        .onClick(() => {
          this.customPopup = !this.customPopup;
        })
        .bindPopup(this.customPopup, {
          builder: this.popupBuilder,
          mask: false,
          popupColor: Color.Transparent, // 气泡的背景色设为透明
          backgroundBlurStyle: BlurStyle.NONE, // 关闭气泡模糊背景
          radius: 0, // 设置气泡的圆角
          shadow: { radius: 0 },
          onStateChange: (e) => {
            this.customPopup = e.isVisible;
          }
        });
    }
    .justifyContent(FlexAlign.Center)
    .width('100%')
    .height('100%');
  }
}
```
 
限制：由于是在气泡自定义内容函数中根组件设置圆角样式，所以不能在bindPopup入参中再设置箭头、阴影、背景颜色等样式，否则会和弹窗根组件设置的样式产生干扰。
