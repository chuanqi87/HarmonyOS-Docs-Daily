[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-convenient-life)

[]()[]()  
# 多设备便捷生活界面
 

[]()[]()
#### 概述

本文从目前流行的垂类市场中，选择便捷生活类应用作为典型案例详细介绍“一多”在实际开发中的应用。一多便捷生活应用包含首页展示、商品展示、图文详情、视频浏览等功能。本文选择美食列表页、店铺页、商品详情页、图文详情页、视频页等作为典型页面进行开发，遵循多设备的差异性、一致性、灵活性和兼容性，帮助开发者掌握“一多”能力。
 
便捷生活类应用对垂类内的核心功能进行了独特设计，以展示更多商品选择：
 

- 店铺页，多端适配不同形态的弹窗用以进行商品规格的选择，贴合用户交互习惯。

 

- 商品详情页，使用滑动伸缩方式展示商品图，突出商品样式，解决多端大图展示问题。

- 图文详情页，以多种形式实现“一多”布局并加入图片放大和沉浸式浏览的交互设计，让用户有更好的浏览体验。

- 视频详情页，模糊显示直播背景，统一页面主题，实现沉浸式观看。

 
当前系统的产品形态包括手机、折叠屏、平板。下文将围绕这些产品形态，从UX设计、架构设计、页面开发三个角度，给出符合“一多”应用的参考样例，介绍“一多”便捷生活应用的最佳实践。
 

- [UX设计](#section389361912304)章节介绍便捷生活应用的交互逻辑和设计要点，开发者可直接应用。

- [架构设计](#section161011524314)章节建议“一多”应用采用结构清晰的三层目录。

- [页面开发](#section380651612378)章节将页面划分为不同区域，按开发顺序介绍如何使用自适应布局和响应式布局实现不同的UI效果。

 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/j5X1eLOsR8GB06yx1JIXKg/note_3.0-zh-cn.png) 

阅读本文前，开发者需熟悉[ArkUI（方舟UI框架）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkui)和页面开发的“一多”能力（参考[一次开发，多端部署概览](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-overview)）。下文将详细介绍它们在“一多”开发实践中如何使用。
 

 
[]()[]()
#### UX设计

便捷生活类的多设备响应式设计指南，参见文章[便捷生活类](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/convenient-life-0000001957252465)。
 
 
[]()[]()
#### 架构设计

HarmonyOS的分层架构包括产品定制层、基础特性层和公共能力层，构建清晰、高效、可扩展的设计架构。更多详情信息请参考[分层架构设计](https://developer.huawei.com/consumer/cn/doc/doccenter-architecture/bpta-layered-architecture-design)的逻辑设计。
 
 
[]()[]()
#### 页面开发

本章介绍便捷生活应用中如何使用“一多”的布局能力，完成页面层级的一套代码、多端适配。下文将从不同页面展开，介绍每个页面区域使用到具体的布局能力，帮助开发者从0到1进行便捷生活应用的开发。
 
 
[]()[]()
#### [h2]布局能力

本节介绍不同页面的具体布局能力，帮助开发者进行便捷生活应用的开发。
 
首页
 
首页包含入口图标和商品卡片等页面跳转入口及商品推荐信息，帮助用户浏览和挑选商品。观察首页在不同设备上的UX设计图，可以进行以下设计：
 

- 将首页划分为5个区域，效果图如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
首页
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/4hFxyXZ4Ryyd_WHzyAkp5Q/zh-cn_image_0000002193851384.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/twCQDalDReuerB99fyJwOQ/zh-cn_image_0000002193851504.png)
   |    
  
 
 
首页的5个基础区域介绍及实现方案如下表所示：
  


 | 
编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
顶部功能区
   | 
使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸，在lg断点采用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件填充中间空白区域。
  
 
 | 
2
   | 
菜单列表
   | 
使用[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)组件，借助栅格组件能力监听断点变化改变列数，设置aspectRatio属性实现缩放能力。
  
 
 | 
3
   | 
秒杀列表
   | 
[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件实现延伸能力。
  
 
 | 
4
   | 
商品列表
   | 
使用[WaterFlow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow)容器，实现一列到多列的切换。在sm断点下依赖断点控制设置WaterFlow的columnsTemplate属性为2，在md断点下设置columnsTemplate为3，在lg断点下设置columnsTemplate为4。
  
 
 | 
5
   | 
菜单导航栏
   | 
借助[栅格](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1061332817545)监听断点变化改变位置。
  
  
 
 

 
美食列表
 
美食列表页显示推荐美食。在大屏设备上，通过增加列数来优化布局，从而提升用户获取信息的效率。观察美食列表页在不同设备上的UX设计图，可以采取以下设计策略：
 

- 将美食列表页划分为3个区域，效果图如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
美食列表页
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/jbrlgwqvTceqWkM_H7F1bg/zh-cn_image_0000002194011128.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/0MFZXMUOSyyc4mbqVJNXQA/zh-cn_image_0000002229451305.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/frFr2LEwTW6hDKTOvKEBeg/zh-cn_image_0000002193851516.png)
 

  
  
 
 
美食列表页的3个基础区域介绍及实现方案如下表所示：
  


 | 
编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
顶部功能区
   | 
使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸，在lg断点采用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)填充中间空白区域。
  
 
 | 
2
   | 
菜单列表
   | 
[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件实现延伸能力。
  
 
 | 
3
   | 
美食列表
   | 
响应式布局的[栅格](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1061332817545)布局，设置aspectRatio属性实现缩放能力。
  
  
 
 

 
店铺页
 
店铺页展示店铺信息和所有商品，侧边栏支持快速切换。用户可以选择商品规格，弹窗以不同形态显示，贴合操作习惯。观察店铺页在不同设备上的UX设计图，可以进行如下设计：
 

- 将店铺页划分为4个区域，效果图如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
店铺页
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/IMjjP-oXSZCKT7PAc8-wzg/zh-cn_image_0000002193851508.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/2VFo1H5VT_Gchswb1WFQxA/zh-cn_image_0000002193851440.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/YuFxbjTeREK_WAyBSlMcug/zh-cn_image_0000002194011060.png)
  
 
 | 
店铺页-侧边栏
   |     | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/EGPQRoLbT0-lXQd-djGNEQ/zh-cn_image_0000002229336785.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/o5DGpNWmT1qSKk2Y3nczXQ/zh-cn_image_0000002193851544.png)
  
 
 | 
店铺页-选规格
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/uLmb4vTOQNKHahgRhImtjg/zh-cn_image_0000002229336777.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/uJx7yhk7Sfy6zR1W7o5EVA/zh-cn_image_0000002193851400.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/UaEtWeyCTGuCSN-Iwt-IGQ/zh-cn_image_0000002229336937.png)
  
  
 
 
店铺页的4个基础区域介绍及实现方案如下表所示：
  


 | 
编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
店铺信息展示区
   | 
在父元素上使用[Flex](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-flex)组件实现挪移布局和visibility属性实现样式切换。
  
 
 | 
2
   | 
菜单列表
   | 
使用[Tabs](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs)组件嵌套[Scroll](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-scroll)组件实现顶部页签嵌套列表。
  
 
 | 
3
   | 
购物车
   | 
使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸，在lg断点采用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件填充中间空白区域。
  
 
 | 
4
   | 
选规格弹窗
   | 
使用[bindSheet](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#bindsheet)属性和[PopUp](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-popup)属性实现不同设备上的弹窗显示。
  
  
 
 

- 店铺信息展示区
使用Flex属性的direction属性根据断点切换上下或左右布局。使用visibility属性根据断点切换显隐。
 
```typescript
Flex({
  direction: this.currentBreakpoint === BreakpointConstants.BREAKPOINT_LG && !this.ifShowSides ?
  FlexDirection.Row : FlexDirection.Column,
  justifyContent: FlexAlign.Start
}) {
  ShopHeader()
    .visibility(this.currentBreakpoint !== BreakpointConstants.BREAKPOINT_LG || this.ifShowSides ?
    Visibility.Visible : Visibility.None)
  ShopSideBar()
    .width(CommonConstants.THIRTY_SEVEN_PERCENT)
    .flexShrink(0)
    .visibility(this.currentBreakpoint === BreakpointConstants.BREAKPOINT_LG && !this.ifShowSides ?
    Visibility.Visible : Visibility.None)
  ShopOrderList()
    .height(CommonConstants.FULL_PERCENT)
  // ...
}
```
 

- 菜单列表
使用Tabs嵌套Scroll组件实现菜单页签切换。
 
```typescript
Tabs({ controller: this.topTabsController }) {
  ForEach(this.tabsList, () => {
    TabContent() {
      ShopMenu().width(CommonConstants.FULL_PERCENT)
    }
  })
}
```
 
```screen
Row() {
  Column() {
    // ...
  }
  // ...
  Scroll(this.scroller) {
    Column() {
      // ...
    }
  }
  // ...
  .nestedScroll({ scrollForward: NestedScrollMode.PARENT_FIRST, scrollBackward: NestedScrollMode.SELF_FIRST })
}
```
 

 

- 选规格弹窗
在sm和md时使用bindSheet（半模态转场）组件实现。在lg规格屏幕使用PopUp实现跟手弹窗。
```screen
Text($r('app.string.select_specification'))
// ...
  .onClick(() => {
    if (this.currentBreakpoint !== BreakpointConstants.BREAKPOINT_LG) {
      this.showPop = true;
    } else {
      this.showPopUp = true;
      this.showPopUpChange = true;
    }
  })
  .bindSheet($$this.showPop, this.popBuilder(), {
    height: SheetSize.FIT_CONTENT,
    backgroundColor: Color.White,
    title: {
      title: $r('app.string.select_specification')
    },
    maskColor: $r('app.color.forty_black')
  })
  .bindPopup(this.showPopUp, {
    builder: this.popBuilder,
    placement: Placement.Left,
    width: $r('app.float.popup_width'),
    mask: { color: $r('app.color.forty_black') },
    onStateChange: (e) => {
      if (!e.isVisible) {
        this.showPopUp = false;
      }
    }
  })
```
 
 

 
商品详情
 
商品详情页展示商品信息，加入上下滑动查看完整商品缩略图的交互设计，使商品全貌展现更直观。侧边栏可查看商品，交互更便捷。观察商品详情页在不同设备上的UX设计图，可以进行以下设计：
 

- 将商品详情页划分为3个区域，效果图如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
商品详情页
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/6RHPK8MuSQKYOYDSo3IXvg/zh-cn_image_0000002193851500.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/bV9d5wTkTnOvU9_ryOQVxA/zh-cn_image_0000002229451365.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/H-icgxc3SB2vKEP1wSFQjg/zh-cn_image_0000002194010996.png)
  
 
 | 
商品详情页-侧边栏
   |     | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/xznKqNVcR8qQMhwKkpNQ5g/zh-cn_image_0000002194010948.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/EwKN1aC9R-qHZJ059_wMKg/zh-cn_image_0000002229336941.png)
  
  
 
 
商品详情页包含3个基础区域，具体介绍及实现方案如下表所示：
  


 | 
编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
商品信息展示区
   | 
绑定onScrollFrameBegin()监听滑动，改变图片高度，实现上下滑动查看缩略图的交互效果。
  
 
 | 
2
   | 
商品信息区
   | 
[Column](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-column)组件实现，内部使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸，同时采用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件填充中间空白区域。
  
 
 | 
3
   | 
购物车
   | 
使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸，同时采用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件填充中间空白区域。
  
  
 
 

- 效果图-交互动画（上下滑动查看完整缩略图）
绑定onScrollFrameBegin()监听滑动，以改变图片高度：
```typescript
@State ifPictureExpansion: Boolean = false;
@State imageHeightExtension: number = 0;
@State imageHeightFold: number = 0;
@State imageHeight: number = 0;
// ...
build() {
  NavDestination() {
    Scroll(this.informationScroller) {
      GridRow({
        columns: this.currentBreakpoint === BreakpointConstants.BREAKPOINT_LG && !this.ifShowSides ?
        BreakpointConstants.GRID_ROW_COLUMNS[2] : 1
      }) {
        GridCol({
          span: this.currentBreakpoint === BreakpointConstants.BREAKPOINT_LG && !this.ifShowSides ?
          BreakpointConstants.GRID_COLUMN_SPANS[7] : 1
        }) {
          if (this.currentBreakpoint !== BreakpointConstants.BREAKPOINT_LG || this.ifShowSides) {
            DishHead({
              ifPictureExpansion: this.ifPictureExpansion,
              imageHeightExtension: this.imageHeightExtension,
              imageHeightFold: this.imageHeightFold,
              imageHeight: this.imageHeight
            })
          } else {
            DishSideBar()
          }
        }

        // ...
      }
    }
    // ...
    .onScrollFrameBegin((offset: number, state: ScrollState) => {
      if (!this.ifPictureExpansion && offset < 0) {
        this.imageHeight = this.imageHeightExtension;
        this.ifPictureExpansion = true;
        return { offsetRemain: 0 };
      } else if (this.ifPictureExpansion && offset > 0) {
        this.imageHeight = this.imageHeightFold;
        this.ifPictureExpansion = false;
        return { offsetRemain: 0 };
      } else {
        return { offsetRemain: offset };
      }
    })
  }
  // ...
}
```
 
 

 
微详情页
 
微详情页显示推荐商品信息，不同设备上列数不同，以增加信息量。观察折叠屏上的UX设计图，可进行以下设计：
 

- 效果图如下：

  


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
微详情页
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/pZ-18IG-RYCZK3x5qBlQmQ/zh-cn_image_0000002193851452.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/OurUL6CrSXidvJfHoYP_ng/zh-cn_image_0000002194011044.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/IGvPcuyWQxSTgBcJpCdyQQ/zh-cn_image_0000002229451421.png)
  
  
 
  


 | 
简介
   | 
实现方案
  
  
 | 
微详情页
   | 
使用[WaterFlow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow)容器，实现一列到多列的切换。在sm断点下依赖断点控制设置WaterFlow的columnsTemplate属性为1，在md断点下设置columnsTemplate为2，在lg断点下设置columnsTemplate为3。
  
  
 
 
电影列表页
 
电影列表页展示推荐的电影信息，为LG规格的屏幕提供了三种设计范式，开发者可自行选择参考。观察电影列表页在不同设备上的UX设计图，可以进行如下设计：
 

- 将电影列表页划分为3个区域，效果图如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
电影列表页-范式1
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/auswPdOET4yYFah6s3h61w/zh-cn_image_0000002229451325.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/W-UzlUw3Ry6zIO9lbiba1Q/zh-cn_image_0000002229336909.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/vqKF33VDT1CmBjJLe4jJug/zh-cn_image_0000002229451373.png)
  
 
 | 
电影列表页-范式2
   |     |     | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/VrcEmNsGRFGFJROOQxvuXA/zh-cn_image_0000002194011024.png)
  
 
 | 
电影列表页-范式3
   |     |     | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/fLR-iWddRi6c8C5RNpG0FQ/zh-cn_image_0000002193851488.png)
  
  
 
 
电影列表页的3个基础区域介绍及实现方案如下表所示
  


 | 
编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
顶部功能区
   | 
使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸，同时采用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件填充中间空白区域。
  
 
 | 
2
   | 
即将上映
   | 
[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件实现延伸能力，通过listDirection调整方向。
  
 
 | 
3
   | 
正在热映
   | 
使用[WaterFlow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow)容器，实现一列到多列的切换。在sm断点下依赖断点控制设置WaterFlow的columnsTemplate属性为1，在md断点下设置columnsTemplate为2，在lg断点下设置columnsTemplate为3。
  
  
 
 

 
电影简介页
 
电影简介页展示电影的具体信息，在LG规格的屏幕上采用左右布局，充分利用空间。观察电影简介页在不同设备上的UX设计图，可进行如下设计：
 

- 将电影简介页划分为3个区域，效果图如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
电影简介页
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/CDFqTrGgR8-9WTEfqXydUA/zh-cn_image_0000002193851460.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/by1OjB8YR06syndTZaoVgA/zh-cn_image_0000002229336925.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/Z0LrmKiTT76ubboaUHWQIA/zh-cn_image_0000002194011032.png)
  
  
 
 
电影简介页的3个基础区域介绍及实现方案如表所示：
  


 | 
编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
顶部功能区
   | 
使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸。
  
 
 | 
2
   | 
电影信息
   | 
利用响应式布局的栅格布局，使用[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)组件实现挪移布局，设置aspectRatio属性实现缩放能力。
  
 
 | 
3
   | 
电影详情区
   | 
使用tabs嵌套column，不同模块标题使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸，同时采用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件填充中间空白区域。同多设备长视频界面搜索发现，内容使用[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件实现延伸能力。
  
  
 
 

 
选影院页
 
选影院页展示影院列表供用户选择，并提供电影海报预览。观察选影院页在不同设备上的UX设计图，可以进行以下设计：
 

- 将选影院页划分为3个区域。效果图如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
选影院页-范式1
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/rvcET9v0RRex48-Gq59_Tw/zh-cn_image_0000002229451277.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/_GHhYDl5RQONwTVRh9QyUA/zh-cn_image_0000002229336733.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/dbukaJOtSbOTqe8Nk87QCg/zh-cn_image_0000002194011112.png)
  
  
 
 
选影院页面的3个基础区域介绍及实现方案见下表：
  


 | 
编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
顶部功能区
   | 
使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸。
  
 
 | 
2
   | 
电影海报
   | 
[Swiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper)组件，指定displayCount属性实现占比能力，设置aspectRatio属性实现缩放能力。
  
 
 | 
3
   | 
电影列表
   | 
使用[Tabs](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs)组件+[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件，实现重复布局。
  
  
 
 

 
首页-推荐页
 
首页-推荐页展示推荐的图文简略信息，不同设备上以不同列数呈现，增加信息量。观察首页-推荐页在不同设备上的UX设计图，可以进行如下设计：
 

- 将首页-推荐页划分为3个区域，效果图如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
首页-推荐页
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/XVAWJjgrRVmNet1Nb1bPHQ/zh-cn_image_0000002193851448.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/V91hifTBR82KEQgIGFnUlg/zh-cn_image_0000002194010952.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/_nth0fkbQRuALJi_eTXQQw/zh-cn_image_0000002193851412.png)
  
  
 
 
推荐页的3个基础区域及其实现方案见下表：
  


 | 
编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
顶部功能区
   | 
使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸，同时采用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件填充中间空白区域。
  
 
 | 
2
   | 
推荐展示区
   | 
使用[WaterFlow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow)容器，实现一列到多列的切换。在sm断点下依赖断点控制设置WaterFlow的columnsTemplate属性为2，在md断点下设置columnsTemplate为3，在lg断点下设置columnsTemplate为4。
  
 
 | 
3
   | 
菜单导航栏
   | 
通过监听断点的变化来调整菜单导航栏的位置。
  
  
 
 
首页-关注页
 
首页-关注页展示用户的关注列表及其最新发布的图文信息。提供了三种范式，开发者可自行选择参考。观察首页-关注页在不同设备上的UX设计图，可以进行如下设计：
 

- 将首页-关注页划分为4个区域，效果图如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
首页-关注页-范式1
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/3xVMvO06QqGJ68N-YriP8A/zh-cn_image_0000002229336821.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/XsYa7OVaS_u3HRYvnQCKSw/zh-cn_image_0000002193851496.png)
 

   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/SjHJbu_bSE-R3cPeBlLYfA/zh-cn_image_0000002229336793.png)
  
 
 | 
首页-关注页-范式2
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/0wNaM_CfQ9i0ec-nKuUCiA/zh-cn_image_0000002193851444.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/DvFKdZZNRMa9GgvBVpu36g/zh-cn_image_0000002193851372.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/ZrszIR_7QK2DBdG8kzX9lg/zh-cn_image_0000002229336781.png)
  
 
 | 
首页-关注页-范式3
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/aPvxnavqSMysnUbTQmFSmA/zh-cn_image_0000002229451261.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/zxirxTbXRnaQ7F5nUjtAsw/zh-cn_image_0000002229336765.png)
   | 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/lfYWX6HvTL2L-5CCcBFjzA/zh-cn_image_0000002194011088.png)
  
  
 
 
首页的4个基础区域介绍及实现方案见下表：
  


 | 
编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
顶部功能区
   | 
使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸，同时采用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件填充中间空白区域。
  
 
 | 
2
   | 
关注列表
   | 
[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件实现延伸能力。
  
 
 | 
3
   | 
关注详情
   | 
使用[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件实现重复布局。
  
 
 | 
4
   | 
菜单导航栏
   | 
通过监听断点的变化来调整菜单导航栏的位置。
  
  
 
 

 

 
短视频详情页
 
短视频详情页提供视频播放及相关功能按钮，支持边看视频边看评论的页面设计。观察短视频页在不同设备上的UX设计图，设计如下：
 

- 将短视频页划分为4个区域，具体效果如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
短视频详情页-范例1
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/IzhaNgecTZ-sSkocAVcl0Q/zh-cn_image_0000002229451357.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/tz3jbKooRS-9wzq5302hRg/zh-cn_image_0000002193851472.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/LNbgYYwtQNeTTO3hmTxMmw/zh-cn_image_0000002193851464.png)
  
 
 | 
短视频详情页-范例2
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/woo4egQyTTywT7vXEkx0Fw/zh-cn_image_0000002194011092.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/oS8ogBssRniDAsbov_JNQg/zh-cn_image_0000002229451273.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/NIYYxUR1Ry-1kIl9tMWuZg/zh-cn_image_0000002194011140.png)
  
 
 | 
侧边栏-评论
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/b_a4bSdPTfyCHL7bSyxCLA/zh-cn_image_0000002229451361.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/yHb94yWAR_OLhHyRJARXeQ/zh-cn_image_0000002193851364.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/c6EXEzySQayYOB1m7uaOTw/zh-cn_image_0000002229451317.png)
  
 
 | 
短视频详情页-标签页信息栏
   |     | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/lA3rp6-lQMq99dLnjgjC3Q/zh-cn_image_0000002229336745.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/XxouXL1sRuaCBUHe6hBPOQ/zh-cn_image_0000002229451297.png)
  
  
 
 
短视频详情页包含4个基础区域，具体介绍及实现方案如下表所示：
  


 | 
编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
短视频展示区
   | 
使用[Stack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-stack)组件实现Video组件和Text组件、Image组件的堆叠效果，其中Video组件使用.align(Alignment.Center)实现居中。
  
 
 | 
2
   | 
菜单导航栏
   | 
通过监听断点的变化来调整菜单导航栏的位置。
  
 
 | 
3
   | 
视频评论区
   | 
使用[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件实现重复布局，在sm规格使用bindSheet实现半模态，在md和lg规格下使用[Row](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-row)组件呈左右布局。
  
 
 | 
4
   | 
标签页信息栏
   | 
使用[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件实现重复布局。
  
  
 
 

 
直播页
 
直播页播放直播并展示用户评论，背景使用模糊图片以增强观看体验。观察直播页在不同设备上的UX设计图，可以进行以下设计：
 
 

- 直播页划分为3个区域，具体效果如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
直播页
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/zdyQ-VJBTuOwqx3XlG1Wew/zh-cn_image_0000002229451309.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/B0wRttK2QuuMNPn-C-QWkA/zh-cn_image_0000002193851468.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/lZDCetH1Qzye9BfViJ6G2Q/zh-cn_image_0000002229336805.png)
  
  
 
 
直播页的基础区域介绍及实现方案如下表所示：
  


 | 
编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
直播区
   | 
使用[Stack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-stack)容器组件实现Video组件和Text组件、Image组件的堆叠效果，其中Video组件使用.align(Alignment.Center)实现居中，背景模糊效果参考下方代码。
  
 
 | 
2
   | 
评论区
   | 
使用[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件实现重复布局。
  
 
 | 
3
   | 
评论输入区域
   | 
使用[TextInput](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textinput)组件实现。
  
  
 
 

 

- 直播区-背景模糊效果
```typescript
SideBarContainer(SideBarContainerType.Embed) {
  LivingComments()
    .width(this.currentBreakpoint === BreakpointConstants.BREAKPOINT_LG ?
    CommonConstants.FORTY_PERCENT_STRING : CommonConstants.THIRTY_SEVEN_PERCENT)
  LivingHome()
}
.width(CommonConstants.FULL_PERCENT)
.backgroundImage($r('app.media.fm2_img'))
.backgroundBlurStyle(BlurStyle.BACKGROUND_THICK, {
  colorMode: ThemeColorMode.DARK,
  adaptiveColor: AdaptiveColor.DEFAULT
})
.backgroundImageSize({
  width: CommonConstants.FULL_PERCENT,
  height: CommonConstants.FULL_PERCENT
})
```
 

 
图文详情页
 
图文详情页展示商品具体信息。观察不同设备上的UX设计图，可以进行如下设计：
 

- 将图文详情页划分为7个区域，效果图如下： 


 | 
示意图
   | 
sm
   | 
md
   | 
lg
  
  
 | 
图文详情页
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/Zu71Hts4SpeQe0wb4qzJ1A/zh-cn_image_0000002194010956.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/CIPPVVBKShON2A0Fx6aF2w/zh-cn_image_0000002193851528.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/4UDxF6xMSdmFiyMUsZQbUQ/zh-cn_image_0000002229336737.png)
  
 
 | 
图文详情页-上图下文
   |     | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/4eU1YoDfRQmk6EQ4qnBfMQ/zh-cn_image_0000002229451289.png)
   |    
 
 | 
侧边栏-商品详情
   |     | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/vYOgTni4RUKSuVZDe1nhgw/zh-cn_image_0000002194011064.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/WY6zCzDhRdabDwikNeeJCg/zh-cn_image_0000002194011040.png)
  
 
 | 
侧边栏-个人主页
   |     | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/RfKaQDqyTTau6UeoSAosHA/zh-cn_image_0000002229451337.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/W0eb0cYRTW6TJt5pTOCaMg/zh-cn_image_0000002229451257.png)
  
  
 
 
图文详情页的7个基础区域及其实现方案如下表所示：
  


 | 
编号
   | 
简介
   | 
实现方案
  
  
 | 
1
   | 
顶部功能区
   | 
使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸，同时采用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件填充中间空白区域。
  
 
 | 
2
   | 
图片展示区
   | 
[Swiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper)组件，设置aspectRatio属性实现缩放能力。
  
 
 | 
3
   | 
文章详情
   | 
使用column组件展示文章详情。
  
 
 | 
4
   | 
底部功能区
   | 
使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸。
  
 
 | 
5
   | 
评论区
   | 
使用TextInput组件实现。
  
 
 | 
6
   | 
商品详情
   | 
使用column组件，设置aspectRatio属性实现缩放能力。
  
 
 | 
7
   | 
个人主页
   | 
使用[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件实现重复布局。
  
  
 
 

- 上图下文有三种范式，可以通过调节swiper展示 


 | 
范式一
   | 
范式二
   | 
范式三
  
  
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/07od9SPMQqOgwlh_IkXLkA/zh-cn_image_0000002229451405.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/7ljYxUEKQ42IhjYabUkY2A/zh-cn_image_0000002229451249.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/8eJyJxxYQayRs0WMrv8wTQ/zh-cn_image_0000002194011012.png)
  
  
 
 

- 交互效果 


 | 
点击缩放
   | 
双指滑动缩放
   | 
上滑沉浸式浏览
  
  
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/CFNlfTk3Rla1EXKVfCKxww/zh-cn_image_0000002194011056.gif)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/hlinCSkeQUy3pvMkPRTN_A/zh-cn_image_0000002229336921.gif)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/SVpl520iRkmgGAxcgxIpqw/zh-cn_image_0000002193851512.gif)
  
  
 
 
```typescript
Image(item)
// ...
  .onClick(() => {
    this.getUIContext().animateTo({
      duration: CommonConstants.ANIMATE_DURATION,
      curve: Curve.Friction
    }, () => {
      this.isFullScreen = true;
      this.fullImageIndex = index;
    });
  })
  .gesture(
    PinchGesture({ fingers: 2 })
      .onActionUpdate((event: GestureEvent) => {
        this.getUIContext().animateTo({
          duration: CommonConstants.ANIMATE_DURATION,
          curve: Curve.Friction
        }, () => {
          this.isFullScreen = true;
          this.fullImageIndex = index;
        });
      })
  )
```
 

 
[]()[]()
#### 示例代码


- [多设备便捷生活界面](https://gitcode.com/harmonyos_samples/multi-convenient-life)
