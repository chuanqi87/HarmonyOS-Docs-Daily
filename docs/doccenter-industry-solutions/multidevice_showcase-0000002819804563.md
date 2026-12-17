[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/multidevice_showcase-0000002819804563)

[]()[]()  
# 一多适配实战案例
 

[]()[]()
#### 概述

“一次开发，多端部署”（下称“一多”）是HarmonyOS的开发理念之一：一套工程代码，部署到手机、折叠屏、平板等多种形态的设备上。本文聚焦一多中的“页面自适应”——同一套ArkTS声明式UI代码，随屏幕尺寸、横竖方向、折叠状态等窗口变化自适应调整布局，为不同设备提供一致的交互体验。
 
全文围绕四个场景，以购物类应用的形式展开：
  


 | 
场景
   | 
说明
  
  
 | 
轮播图
   | 
分屏平铺 / 封面流 / 区域拉伸三种[Swiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper)方式，通过displayCount、容器高度、宽高比等几何参数随[断点](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout)联动
  
 
 | 
弹窗
   | 
底部弹窗与居中弹窗两种呈现按窗口形态自动选择，折叠态、横竖屏切换时关闭后按新形态接续
  
 
 | 
表单
   | 
GridRow[栅格](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridrow)：窄屏上下堆叠、宽屏左右分栏；矮屏压缩品牌区保表单完整可见；协议说明弹窗
  
 
 | 
相机
   | 
悬停分栏 + 预览窗口旋转锁定 + 拍照/扫码双模式 + 智感握姿镜像 + 横竖屏按钮重排
  
  
 
 
 
[]()[]()
#### 效果预览

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/KHbi2IiIRneUQiH5d4GvXg/zh-cn_image_0000002791298824.png) 
 
各场景的完整效果截图与实现见对应章节。
 
 
[]()[]()
#### 关键场景：轮播图

 
[]()[]()
#### [h2]场景描述

轮播图承载首页推广位的内容展示。本示例以购物类应用首页为例，基于[Swiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper)提供三种呈现——分屏平铺、封面流、区域拉伸，分别适合"素材充足并排展示"、"单卡聚焦、相邻露边"、"单图宽屏压缩高度"的内容形态。
 
 
[]()[]()
#### [h2]分屏平铺（TiledBanner）

场景描述
 
适合素材充足、需并排展示的推广位（活动推广、新品推荐、内容入口），每屏并排完整展示多张同比例横幅，大屏信息密度随屏幕宽度提升。适用于横幅同比例的素材集。
 
效果预览
  


 | 
折叠外屏·竖屏（SM，每屏1张）
   | 
展开内屏·宽屏（LG，每屏3张）
  
  
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/jnW0S4RdTva9NKjB8oJV_A/zh-cn_image_0000002820019787.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/F-Dbx0qNTwu1L9UqSIawKg/zh-cn_image_0000002820019795.png)
  
  
 
 
实现原理
 
通过displayCount(n, swipeByGroup)让Swiper每屏同时展示n张图片，n由宽度断点决定——SM每屏1张、MD 2张、LG 3张、XL 4张，大屏信息密度随屏幕宽度提升。容器高度=单卡宽度÷素材宽高比（单卡宽度为扣除(n−1)×itemSpace间距后的均分值），任意断点下图片比例一致。
 
每屏张数由WidthBreakpointType按宽度断点取值（1/2/3/4），直接绑定到displayCount(n, true)；swipeByGroup: true使每次滑动移动一组（n张），翻页节奏与并排展示一致。
 
开发步骤
 
Swiper根据WidthBreakpointType的取值设置每屏展示张数，实现并排平铺：
 
```ts
Swiper() {
  ForEach(this.images, (img: Resource, idx: number) => {
    Image(img)
      .id(`banner-item-${idx}`)
      .width('100%')
      .height('100%')
      .objectFit(ImageFit.Contain)
  }, (img: Resource, idx: number) => `banner-${idx}-${this.rawKey(img)}`)
}
.width('100%')
.height(this.boxHeight())
.displayCount(this.perScreenCount(), true)
.itemSpace(ITEM_SPACE_VP)
.onAreaChange((oldArea: Area, newArea: Area) => {
  const width = newArea.width as number;
  if (width > 0 && width !== this.measuredWidth) {
    // ...
    this.measuredWidth = width;
  }
})
.loop(true)
.autoPlay(true)
.indicator(new DotIndicator().color('#CCCCCC').selectedColor('#007DFF'))
.borderRadius($r('app.float.card_corner_radius'))
```
 
 
[]()[]()
#### [h2]封面流（CoverFlowBanner）

场景描述
 
适合品牌专区、精选推荐等"单张偏大、两张偏小"的中等宽度内容位：单卡聚焦、相邻露边，兼顾单张素材的展示尺寸与多素材的浏览引导。
 
效果预览
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/hIlFwDaQRsOQ3KICOI7igw/zh-cn_image_0000002791143726.png) 
 
实现原理
 
displayCount(1)单卡聚焦，prevMargin / nextMargin让左右相邻卡探出容器边缘、主卡居中。容器高度按断点计算：窄屏完整展示，宽屏下限高，卡片宽度由容器高度与素材比例计算得出，任意断点下图片比例一致；Math.max(0, ...)兜底——卡片宽≥容器宽时不露边，不产生负margin。
 
容器高、卡片宽、露边量三个参数计算方式：卡片宽=容器高×素材比例，露边量=（容器宽−卡片宽）÷2，负值取0。
 
开发步骤
 
参数计算实现为CoverFlowBanner.ets的私有方法：
 
```ts
// Cover-flow banner: displayCount(1) with prev/nextMargin to peek side cards
import { WindowUtil } from '../../utils/WindowUtil';
import { Logger } from '../../utils/Logger';
import { LogTagConstants } from '../../common/AppConstants';

const TAG: string = LogTagConstants.HOME_PAGE;

const BANNER_ASPECT_RATIO: number = 3;
const ITEM_SPACE_VP: number = 8;

@ComponentV2
export struct CoverFlowBanner {
  @Require @Param images: Resource[];
  @Local measuredWidth: number = 0;

  private isLandscapeLike(): boolean {
    return WindowUtil.getInstance().widthBp !== WidthBreakpoint.WIDTH_SM;
  }

  private boxHeight(): number {
    if (this.measuredWidth <= 0) {
      return 0;
    }
    if (this.isLandscapeLike()) {
      return this.measuredWidth / 4.5;
    }
    return this.measuredWidth / BANNER_ASPECT_RATIO;
  }

  private cardWidth(): number {
    return this.boxHeight() * BANNER_ASPECT_RATIO;
  }

  private sideMargin(): number {
    return Math.max(0, (this.measuredWidth - this.cardWidth()) / 2);
  }

  // Rawfile path embedded in the key so swapping the language-specific image set
  // produces new keys and ForEach rebuilds the items instead of reusing stale ones
  private rawKey(res: Resource): string {
    const params: Array<string | number> | undefined = res.params;
    if (params && params.length > 0) {
      return `${params[0]}`;
    }
    return '';
  }

  build() {
    Swiper() {
      // ...
    }
    .width('100%')
    .height(this.boxHeight())
    .displayCount(1)
    .prevMargin(this.sideMargin())
    .nextMargin(this.sideMargin())
    // ...
  }
}
```
 
Swiper根据这三个参数设置布局属性，实现露边布局：容器高即卡片高，左右margin各让出半个露边量——主卡居中、相邻卡探出容器边缘。
 
```ts
Swiper() {
  // ...
}
.width('100%')
.height(this.boxHeight())
.displayCount(1)
.prevMargin(this.sideMargin())
.nextMargin(this.sideMargin())
// ...
```
 
 
[]()[]()
#### [h2]区域拉伸（StretchBanner）

场景描述
 
适合单张大图的推广位（活动主入口、品牌推广等），宽屏下需压缩高度展示，适用于素材简洁、内容简单的图片。
 
效果预览
  


 | 
单屏竖窗（3:1 原比例）
   | 
展开内屏宽窗（压缩至 6:1）
  
  
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/V5r8F_joTgO02hCskkAZ8w/zh-cn_image_0000002819864281.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/LzB8ZhW9QOKO3843MeGIqA/zh-cn_image_0000002820024295.png)
  
  
 
 
实现原理
 
区域拉伸方案在宽屏（MD+）让容器宽度铺满、高度减半（3:1→6:1），压缩量由resizable(lattice)九宫格的拉伸区域承担——文字与关键图形所在区域不变形。lattice分割点按原图像素声明，onComplete拿到原图实际尺寸后生成；纵向分割点为空时图片渲染空白，纵向给上下两个固定点。
 
分割点数量是硬约束：fXCount、fYCount取值范围均为[0,5]（[官方Lattice文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-graphics-drawing-lattice)），超限会在createImageLattice创建时抛401，不会静默降级。
 
拉伸带按素材声明为数据（StretchImage { image, xBands?, yBands? }，源像素），缺省yBands时纵向为"上下固定缘+中间整行拉伸"。照片类、图案复杂的素材，如果拉伸区域配置不当，会让关键内容变形。
 
开发步骤
 
Image按声明的拉伸带生成九宫格、在onComplete回传原图尺寸：
 
```ts
Image(item.image)
  // ...
  .objectFit(ImageFit.Fill)
  .autoResize(false)
  .resizable(makeLattice(this.sizes[idx][0], this.sizes[idx][1], item.xBands, item.yBands))
  .onComplete((msg) => {
    this.captureSize(idx, msg?.width ?? 0, msg?.height ?? 0);
  })
```
 
 
[]()[]()
#### 关键场景：弹窗

 
[]()[]()
#### [h2]场景描述

弹窗是应用中信息展示的高频场景。本示例以购物类应用的商品参数弹窗为例，呈现方式按窗口形态判定：直板机等竖向窗口用底部弹窗（内容上下布局：产品图在上、参数列表在下）；折叠屏展开态等横向/方形窗口用居中弹窗（内容左右布局：左图右列表）。
 
点击任意轮播图触发弹窗，折叠态、横竖屏切换时按新窗口形态会话接续。
 
 
[]()[]()
#### [h2]效果预览
 


 | 
底部弹窗（折叠外屏竖窗）
   | 
居中弹窗（展开内屏宽窗）
  
  
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/45-Q8tJQQjCnadrXSNIM4A/zh-cn_image_0000002819869857.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/p4vyCZ4jTNiV0wCQg3E_Eg/zh-cn_image_0000002819869863.png)
  
  
 
 
 
[]()[]()
#### [h2]实现原理

按窗口方向粗分、再按宽度断点细分——平板横屏矮窗下底部弹窗高度不足，居中弹窗能充分利用横向空间；手机横屏宽度落在WIDTH_SM档，仍走底部弹窗。
 
$$双向绑定让Sheet内下拉/遮罩等手势关闭时回写itemSheetVisible——单向绑定收不到关闭事件、动画不结束。内容滚动容器用contentEndOffset避让导航条安全区（滚动容器不直接padding）。
 
两种呈现互斥，同一时刻至多一个可见。打开与关闭都让dialogSession自增，作为"当前会话"的标记；打开时留存弹窗句柄itemDialogId，用户点遮罩/返回关闭时用打开时的dialogSession快照做守卫——只有dialogSession未被后续操作推进时才清理句柄，避免误清已被替换的新弹窗。
 
@Monitor('useCenterDialog')监听呈现方式随窗口形态变化（折叠态切换、横竖屏切换）：先关闭当前呈现，再按新形态延迟重开——Sheet有收起动画，延迟取300ms；居中弹窗取100ms。延迟回调里再比对一次会话id，期间用户已手动关闭则不再重开。
 
 
[]()[]()
#### [h2]开发步骤


- 弹窗类型选择：实现位于components/dialog/ItemDialog.ets（两种呈现的内容组件）与components/list/CategoryPage.ets（打开/关闭/接续）。呈现方式可依据useCenterDialog确定：
```ts
@Computed
get useCenterDialog(): boolean {
  const win: WindowUtil = WindowUtil.getInstance();
  if (win.heightVp > win.widthVp) {
    return false;
  }
  return win.widthBp !== WidthBreakpoint.WIDTH_SM;
}
```
 

- 底部弹窗（竖向窗口）：bindSheet绑定底部弹出面板，内容上下布局：产品图在上、参数列表在下，上划时产品图随滚动同步收缩并左对齐、商品标题渐显；showClose使用组件关闭按钮（居中弹窗组件无关闭按钮，需自绘）。
```ts
Refresh({ refreshing: $$this.refreshing }) {
  // ...
}
// ...
.bindSheet($$this.itemSheetVisible, this.ItemSheetBuilder(), {
  height: sheetHeight(),
  showClose: true
})
```
 

- 居中弹窗（横向/方形窗口）：openCustomDialog创建居中弹窗，内容为左图右列表的左右布局。
```ts
this.getUIContext().getPromptAction().openCustomDialog({
  builder: (): void => {
    this.ItemCenterBuilder();
  },
  autoCancel: true,
  isModal: true,
  alignment: DialogAlignment.Center,
  width: '70%',
  height: '75%',
  // ...
```
 

- 会话接续：完整实现见components/list/CategoryPage.ets。
```ts
private closeItemDialog(): void {
  this.dialogSession += 1;
  if (this.itemSheetVisible) {
    this.itemSheetVisible = false;
    return;
  }
  if (this.itemDialogId >= 0) {
    this.getUIContext().getPromptAction().closeCustomDialog(this.itemDialogId);
    this.itemDialogId = -1;
  }
}
```
 
```ts
@Monitor('useCenterDialog')
onDialogPresentationChange(monitor: IMonitor): void {
  // ...
  const wasSheet: boolean = this.itemSheetVisible;
  const wasDialog: boolean = this.itemDialogId >= 0;
  if (!wasSheet && !wasDialog) {
    return;
  }
  this.closeItemDialog();
  const session: number = this.dialogSession;
  setTimeout((): void => {
    if (session === this.dialogSession && this.dialogItem !== undefined) {
      this.openItemDialog();
    }
  }, wasSheet ? 300 : 100);
}
```
 

 
 
[]()[]()
#### 关键场景：表单

 
[]()[]()
#### [h2]场景描述

表单是信息交互的核心场景。本示例以购物类应用的登录页为例，交付能力：一套组件树随断点在"上下堆叠"与"左右分栏"间自适应重排（旋转时元素原地换位）、矮屏紧凑模式（压缩品牌区保表单完整可见）、协议说明弹窗。表单提交成功后状态经service/LoginService.ets（Preferences持久化）保存，应用重启后保留。
 
 
[]()[]()
#### [h2]效果预览
 


 | 
竖窗（外屏竖向，上下堆叠）
   | 
宽横窗（内屏横向，左右分栏）
  
  
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/jZRtj14QRXKsJKBpsgJNIA/zh-cn_image_0000002791152042.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/grQ8FU_0RHS1u8qL_FUxvA/zh-cn_image_0000002819872019.png)
  
  
 
 
 
[]()[]()
#### [h2]实现原理

[GridRow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridrow) 12列栅格，窄屏品牌区与表单区各占12列（上下堆叠），宽横屏各占6列（左右分栏）。分栏判组合宽度断点与高度断点（lg/xl × 横扁HEIGHT_SM才算宽横屏）。
 
矮屏判定与弹窗矮屏档同源——高度断点落HEIGHT_SM档、或XS宽度屏进入紧凑模式：品牌区高度220→120vp、图标尺寸与表单间距同步压缩，优先保障表单完整可见；宽横屏分栏布局不受紧凑模式影响。
 
协议行中《用户协议》《隐私声明》热点点击后弹出协议内容弹窗（居中、内容区可滚动、"我知道了"关闭），前缀文本点击为勾选切换。
 
 
[]()[]()
#### [h2]开发步骤


- 栅格分栏与自适应重排：判定实现为components/login/LoginBrandArea.ets导出的isLoginSplitLayout()。
```ts
export function isLoginSplitLayout(): boolean {
  const util: WindowUtil = WindowUtil.getInstance();
  const isWide: boolean = util.widthBp === WidthBreakpoint.WIDTH_LG ||
    util.widthBp === WidthBreakpoint.WIDTH_XL;
  return isWide && util.heightBp === HeightBreakpoint.HEIGHT_SM;
}
```
 
LoginPage根据该判定结果编排12列栅格——品牌区与表单区各占一个GridCol，span随分栏状态在6/12列间切换：
 
```ts
GridRow({ columns: 12, gutter: { x: 12, y: 12 } }) {
GridCol({ span: isLoginSplitLayout() ? 6 : 12 }) {
  Column() {
    LoginBrandArea()
  }
  // ...
}
.height(this.brandAreaHeight())

GridCol({ span: isLoginSplitLayout() ? 6 : 12 }) {
  // ...
}
.height(isLoginSplitLayout() ? '100%' : undefined)
```
 

- 矮屏紧凑模式：表单区外层Scroll + constraintSize({ minHeight: '100%' })：无键盘时内容占满视口（保留分栏垂直居中），键盘压缩后自然高度超出、可滚动兜底。

- 协议说明弹窗：弹窗内容为独立子组件components/login/LoginAgreementDialog.ets，背景用语义色app.color.card_background，深浅色自动适配。密码框提供明文/密文切换（InputType.Normal / InputType.Password）。

 
 
[]()[]()
#### 关键场景：相机

 
[]()[]()
#### [h2]场景描述

相机是应用内"拍照上传、扫码识别"的入口。本示例以购物类应用的相机页为例，交付能力：预览窗口旋转锁定（窗口自由旋转时取景不跟着转、预览组件几何不变）、悬停分栏（取景与操作分区、分栏方向随折痕自适应、折痕避让）、拍照/扫码双模式、智感握姿镜像、横竖屏按钮重排。页面按层组织：相机生命周期与状态机留在pages/CapturePage.ets，控件UI拆分为components/capture/下的子组件（按钮集CaptureButtons、全屏操作栏CaptureActionButtons、关闭按钮CaptureCloseButton、扫码覆盖层CaptureScanOverlay、权限提示CapturePermissionHint）。
 
 
[]()[]()
#### [h2]效果预览
 


 | 
说明
   | 
预览
  
  
 | 
横窗：预览画面与真实世界方向一致
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/cfu3XPrkQjqj-2PmPYEA9g/zh-cn_image_0000002820033891.png)
  
 
 | 
竖窗（转屏后）：预览画面方向不变、预览组件几何不变
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/pYtHbQnVRqmY3JLUY8CPHQ/zh-cn_image_0000002791154024.png)
  
 
 | 
悬停分栏（横窗口）：控制区与预览左右分栏，分栏方向随折痕矩形宽高比与窗口方向自适应
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/8YMaTE67TS2jPZnpwDuRDA/zh-cn_image_0000002820034037.png)
  
  
 
 
 
[]()[]()
#### [h2]实现约束


- 申请相机权限：[ohos.permission.CAMERA](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-all#ohospermissioncamera)。

- 申请手势检测权限：[ohos.permission.DETECT_GESTURE](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-all#ohospermissiondetect_gesture)，用于相机页智感握姿感知（[动作感知 API](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-awareness-motion) 自 API 20 起支持，仅此权限可订阅握持手事件）。工程已启用motion.on('holdingHandChanged')握持手与motion.on('operatingHandChanged')操作手双通道订阅：握持手状态实时判定左右手持机，驱动关闭按钮等控件的左右镜像自适应。

 
 
[]()[]()
#### [h2]实现原理


- 预览窗口旋转锁定与方向矫正
窗口跟随系统自由旋转（不锁方向），预览内容通过"surface方向锁定 + 相机侧预览旋转角"实现预览窗口旋转锁定；固定正方形预览层让转屏时组件几何不变。预览组件尺寸固定为正方形（边长=窗口长边）：转屏时长边不变→预览组件几何不变，可见区由窗口裁剪；取景方形化但拍照输出不受影响。
 

- 模块与调用链（两步配合使用）：
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/GP75sRZeRgK5I4d8-ZGTHA/zh-cn_image_0000002791316336.png)
 
isDisplayLocked=true与①的lock: true成对出现：告诉相机服务"应用已锁定surface方向，旋转角由你按设备姿态补偿"。只有①时预览内容方向错误；只有②时窗口重排会带动surface抖动。
 
拍照方向不自行标定：预览旋转角与屏幕显示旋转角相关、拍照旋转角与设备重力方向相关，两者通道独立。拍照前取PhotoOutput.getPhotoRotation()（API 23+无参重载）由系统计算，异常时回退"预览角 + 90°"经验映射。双指捏合变焦：PinchGesture挂页面根容器（不挂控件容器，避免拦截多指手势），目标倍率=起始倍率×手势系数，钳到getZoomRatioRange()范围内。
 

- 悬停分栏（不支持三折叠）
监听display.on('foldStatusChange')，进入悬停态（FOLD_STATUS_HALF_FOLDED，Pura X等竖折机型）自动切换为分栏布局——预览固定在前置摄像头所在半屏、控制区放另一半，中间按官方UX标准留空避让折痕。三折叠的半折态不做悬停分栏：其半折是无稳定上下半屏结构的局部折叠（9种折叠状态组合之一），跟随系统相机行为按常规形态工作。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/SEAnrMvvSJSeNFkUzZQlfA/zh-cn_image_0000002819876331.png)
 
分栏方向读getCurrentFoldCreaseRegion().creaseRects[0]的宽高比（宽≥高=横向折线=上下分）；折痕矩形是物理坐标系（不随窗口旋转），横窗口时方向取反。预览所在半区按纯cutout条带判定（cutoutLeftVp / cutoutRightVp / cutoutTopVp / cutoutBottomVp）——挖孔贴哪缘、预览在哪半（前置摄像头与挖孔同侧），无挖孔数据默认左/上半；不用合并系统条带的leftAvoidVp，横窗口状态栏会淹没挖孔信号。折痕避让参考官方[《折叠屏应用UX体验标准》4.1.4](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/ux-guidelines-foldable-screen-0000001807866557)（上半屏避让16vp(3毫米)、下半屏避让40vp(7毫米)），实现按角色分配：预览半区自折痕避让16vp、控制半区避让40vp，预览居上半屏时与官方取值一致。
 
预览层常驻：XComponent不销毁、全生命周期保持会话，全屏↔悬停、悬停方向切换只改裁剪壳几何（previewClipRect状态驱动），surfaceId不变，避免布局切换时的预览黑帧。页面销毁时display.off('foldStatusChange')注销监听。
 
折叠开合（展开↔折叠，非悬停）的相机处理分两层：前摄交给系统自动切镜——enableAutoDeviceSwitch(true)让系统在内外屏前摄间无缝切换（会话参数自动接续，无黑屏），切换完成后仅刷新变焦范围；后摄与兜底走可用性检查——相机层cameraManager.on('foldStatusChange')回调基于supportedCameras快照检查可用性，当前镜头仍在快照中则不重建（后摄折叠前后通常是同一颗），只有镜头真正消失且系统未接管时才整体重建会话。悬停态相机层不上报该事件，与display层的悬停分栏天然解耦。
 

- 拍照/扫码双模式
页面内"拍照 / 扫码"两个文字按钮原地切换，默认拍照。Camera Kit与Scan Kit互斥使用同一Surface，切换时整体释放一方、再由另一方接管。模式切换需等HAL释放：拍照会话刚释放就让Scan Kit启动相机，customScan.start会抛1000500001——切换前延时300ms、失败重试一次；扫码结束回拍照延时250ms重建，避免CameraInput.open失败黑屏。
 

- 横竖屏按钮重排与智感握姿镜像
按钮布局随窗口形态重排：
  


 | 
形态
   | 
布局
  
  
 | 
竖窗口
   | 
两排靠底边：第一排相册/快门/镜头，第二排拍照/扫码
  
 
 | 
横窗口
   | 
两列贴握姿侧短边垂直居中：握姿侧由外到内为扫码/拍照 + 镜头/快门/相册
  
  
 
 
横屏时按钮组镜像到握持侧、关闭按钮镜像至对侧（右手握持居左上、左手握持居右上），握持侧由智感握姿识别：@kit.MultimodalAwarenessKit的motion.holdingHandChanged（API 20+）检测左手/右手，不可识别时默认右手。双通道提高命中率：holdingHandChanged（握持状态，部分设备不回调）+ operatingHandChanged（操作手状态，配getRecentOperatingHandStatus进页即应用初值）。悬停态设备平放、握姿无意义，控制区固定排列。
 
按钮组最外沿到屏幕边缘统一BUTTONS_EDGE_MARGIN = 40vp（竖屏底距=横屏侧距），横屏侧距与关闭按钮的上距、侧距叠加对应侧安全区避让，竖屏底距为固定40vp；悬停控制区复用同一组按钮子组件、只改排布方向与贴边侧，全形态交互一致。
 

 
 
[]()[]()
#### [h2]开发步骤


- 实现上以组合态枚举+折痕数量双信号区分机型：xxx_WITH_SECOND_xxx组合态（API 15起）仅双折轴设备上报，收到任一即标记isDualAxis并保持；对不经过任何组合态的路径（折叠态直达第一轴悬停、冷启动即悬停），以getCurrentFoldCreaseRegion().creaseRects.length >= 2（两条折痕=两个转轴，真机实测三折叠悬停态下稳定返回2）兜底判定。悬停判定收紧为FOLD_STATUS_HALF_FOLDED && !isDualAxis——三折叠"第一轴半折+第二轴折叠"上报的与双折叠悬停是同一个枚举值，必须靠上述信号排除。
```ts
private markDualAxis(status: display.FoldStatus): void {
  if (this.isDualAxis) {
    return;
  }
  // Composite statuses (xxx_WITH_SECOND_xxx) only exist on dual-fold-axis
  // ...
  const composite: boolean =
    status === display.FoldStatus.FOLD_STATUS_EXPANDED_WITH_SECOND_EXPANDED ||
    // ...
  if (composite) {
    this.isDualAxis = true;
    // ...
    return;
  }
  // Fallback for paths that skip every composite status (e.g. folded ->
  // ...
  try {
    if (display.getCurrentFoldCreaseRegion().creaseRects.length >= 2) {
      this.isDualAxis = true;
      // ...
    }
  } catch (error) {
    // ...
  }
}

private watchFold(): void {
  this.foldCallback = (status: display.FoldStatus): void => {
    this.markDualAxis(status);
    if (status === display.FoldStatus.FOLD_STATUS_HALF_FOLDED && !this.isDualAxis) {
      // ...
          this.isHalfFolded = true;
          this.refreshCreaseDirection();
          // ...
    } else {
      // ...
        this.isHalfFolded = false;
        // ...
    }
    this.kickAdaptDebounce();
  };
  display.on('foldStatusChange', this.foldCallback);
  try {
    const status: display.FoldStatus = display.getFoldStatus();
    this.markDualAxis(status);
    if (status === display.FoldStatus.FOLD_STATUS_HALF_FOLDED && !this.isDualAxis) {
      this.isHalfFolded = true;
      this.refreshCreaseDirection();
      // ...
    }
  } catch (error) {
    // ...
  }
}
```
 

- 切换实现为pages/CapturePage.ets的switchMode()：
```ts
private async switchMode(mode: 'photo' | 'scan'): Promise<void> {
  if (this.mode === mode) {
    return;
  }
  this.mode = mode;
  if (mode === 'scan') {
    await this.startScan();
  } else {
    this.torchOn = false;
    await this.exitScan();
    await this.rebuildCameraLater();
  }
}
```
 

 
 
[]()[]()
#### 基础能力

 
[]()[]()
#### [h2]能力总览

三层数据流：应用入口一次性初始化全局配置 → WindowUtil单例把窗口事件与挖孔信息汇聚为@Trace数据源 → 页面与组件在@Computed / build()中按需订阅；折叠态不经WindowUtil，由相机页直接订阅display API（foldStatusChange / getFoldStatus）。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/o7rF7MoeQIuS9quGTFytYg/zh-cn_image_0000002791324204.png)
 
 
[]()[]()
#### [h2]响应式状态体系

基于状态管理V2（@ComponentV2 + @Local / @Param / @Computed / @Monitor / @ObservedV2 + @Trace）构建：WindowUtil的断点值与安全区值均为@Trace装饰，组件在@Computed或build()中读取即建立依赖，窗口变化自动驱动UI更新，无需手动刷新或事件广播。
 
 
[]()[]()
#### [h2]断点体系


- 宽度断点（UIContext.getWindowWidthBreakpoint()）：XS [0,320) / SM [320,600) / MD [600,840) / LG [840,1440) / XL [1440,+∞) vp，驱动列数、分栏、弹窗形态等横向布局决策。

- 高度断点（getWindowHeightBreakpoint()）：HEIGHT_SM表示"横扁形态"。横竖屏判断建议组合宽度断点与高度断点（如lg/xl × HEIGHT_SM算宽横屏），只看宽度会误判——双折叠设备展开近正方形（md×md），不应触发横屏布局。

- 按断点取值：统一用WidthBreakpointType<T>工具类（utils/BreakpointType.ets）：
```ts
private flowColumnCount(): number {
  return new WidthBreakpointType<number>(2, 3, 4, 4)
    .getValue(WindowUtil.getInstance().widthBp);
}

// Column count follows the width breakpoint (@Trace widthBp), the waterfall is rebuilt on change via @Monitor
@Computed
get columnCount(): number {
  return this.flowColumnCount();
}

// ...
```
 

 
 
[]()[]()
#### [h2]沉浸式与安全区

全局一次性setWindowLayoutFullScreen(true)，不做页面级开关（切换闪跳）。状态栏/导航条/挖孔悬浮于内容之上，各页面按实际暴露面避让：
 

- 固定UI（标题栏、悬浮按钮）：padding/position叠加WindowUtil.topAvoidVp / leftAvoidVp / rightAvoidVp（@Trace，随avoidAreaChange与窗口旋转自动更新）；bottomAvoidVp用于页面底部padding与滚动容器避让（见下条）。

- 滚动容器：用contentEndOffset避让尾部安全区，不建议直接在滚动容器上padding安全区——直接padding会与tab栏等固有间隔叠加出双份空隙。

- 挖孔判定：WindowUtil同时提供纯cutout条带值（cutoutLeftVp等）与合并系统条带的避让值（leftAvoidVp等）。判断"挖孔在哪一侧"用纯cutout值——横窗口时状态栏条带会淹没挖孔信号导致误判。

 
 
[]()[]()
#### [h2]键盘避让

全局KeyboardAvoidMode.RESIZE（键盘弹起压缩窗口高度）。默认OFFSET模式（窗口上抬）在小屏上会把顶部内容推出屏幕外；RESIZE配合页面内Scroll容器（constraintSize({ minHeight: '100%' })）可实现"无键盘时布局不变、键盘压缩后可滚动"。
 
 
[]()[]()
#### [h2]窗口尺寸监听与节流

WindowUtil对on('windowSizeChange')回调做150ms节流。该数值出自官方FAQ《三折叠设备未适配，页面出现错乱、重叠、拉伸、截断等异常情况》——三折叠切换过渡动画约300ms，150ms节流后仅触发1~2次布局重算，可避免折叠过程中频繁重排（[官方FAQ链接](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-app-framework-multi-device-1)）。官方《响应式布局》最佳实践同时建议：回调内重取断点、仅在断点真正变化时更新状态变量（用"断点值去重"替代无差别刷新）——本工程以150ms节流落实前者，后者依赖@Trace特性：同值赋值不触发UI刷新（[响应式布局最佳实践](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout)）。
 
 
[]()[]()
#### [h2]深色主题

resources/dark/element/color.json覆盖浅色语义色；工程内自定义颜色声明app.color.*资源（base/dark双份），组件内引用语义色或资源色，深浅色自动适配。入口setColorMode(COLOR_MODE_NOT_SET)跟随系统开关（调用链见"能力总览"）。
 
 
[]()[]()
#### 环境准备

 
[]()[]()
#### [h2]软件要求


- 本示例基于DevEco Studio 6.1.1 Release版本进行编译运行。

- 本示例基于API Version 24 Release版本进行开发与验证。

 
 
[]()[]()
#### [h2]硬件要求


- 手机（含折叠屏）：HarmonyOS 6.1.1（API Version 24）及以上。

- 平板：HarmonyOS 6.1.1（API Version 24）及以上。

 
 
[]()[]()
#### 工程目录

```ts
├── entry/src/main/ets                     // 代码区
│   ├── entryability
│   │   └── EntryAbility.ets               // 入口能力（沉浸式/键盘避让/深浅色一次性初始化）
│   ├── entrybackupability
│   │   └── EntryBackupAbility.ets         // 备份能力
│   ├── pages
│   │   ├── Index.ets                      // 首页（HdsNavigation + HdsTabs 三页签 + 标题栏入口）
│   │   ├── LoginPage.ets                  // 表单页（栅格分栏编排，UI 拆至 components/login/）
│   │   ├── CapturePage.ets                // 相机页（状态机编排，控件拆至 components/capture/）
│   │   └── ProductDetailPage.ets          // 商详页（多布局编排，块拆至 components/detail/）
│   ├── components                         // 子组件按业务模块归档
│   │   ├── banner                         // 轮播图三方案
│   │   │   ├── TiledBanner.ets            //   方案一：分屏平铺
│   │   │   ├── CoverFlowBanner.ets        //   方案二：封面流
│   │   │   └── StretchBanner.ets          //   方案三：区域拉伸（lattice）
│   │   ├── dialog
│   │   │   └── ItemDialog.ets             // 弹窗两种呈现内容（Sheet / 居中）
│   │   ├── list
│   │   │   ├── CategoryPage.ets           // 品类列表页（WaterFlow 瀑布流 + 弹窗编排）
│   │   │   └── ProductCard.ets            // 商品卡片
│   │   ├── login
│   │   │   ├── LoginBrandArea.ets         // 表单页品牌区
│   │   │   └── LoginAgreementDialog.ets   // 协议弹窗内容
│   │   ├── capture
│   │   │   ├── CaptureButtons.ets         // 快门/镜头/相册/模式切换按钮集
│   │   │   ├── CaptureActionButtons.ets   // 全屏操作栏（竖横两套排布）
│   │   │   ├── CaptureCloseButton.ets     // x 关闭按钮（握姿镜像）
│   │   │   ├── CaptureScanOverlay.ets     // 扫码框 + 轻触点亮
│   │   │   └── CapturePermissionHint.ets  // 权限拒绝提示
│   │   └── detail
│   │       └── SpecGroupBlock.ets         // 规格参数组头（List header吸顶）+ 属性行块（商详/弹窗共用）
│   ├── service
│   │   ├── ProductService.ets             // 商品数据服务
│   │   └── LoginService.ets               // 表单提交状态服务（Preferences 持久化）
│   ├── model
│   │   ├── Product.ets                    // 商品数据模型
│   │   └── StretchImage.ets               // 拉伸图模型（图 + 拉伸带）与 lattice 工具函数
│   ├── common
│   │   ├── AppConstants.ets               // 路由/日志/Tab/登录存储常量与数据语言函数
│   │   ├── LocaleState.ets                // 系统语言状态（数据/图片语言切换数据源）
│   │   └── BasicDataSource.ets            // 懒加载数据源基类
│   ├── utils
│   │   ├── WindowUtil.ets                 // 窗口断点与安全区唯一数据源
│   │   ├── BreakpointType.ets             // 断点值映射工具类
│   │   ├── JsonUtil.ets                   // JSON 序列化/反序列化工具
│   │   ├── StickyGroupUtil.ts             // 规格吸顶几何常量（组头行高/分组间距）
│   │   └── Logger.ets                     // 日志工具（hilog 封装）
│   └── resource
│       ├── TabResources.ets               // Tab 图标资源
│       ├── ListResources.ets              // 列表页图标与横幅资源
│       └── LoginResources.ets             // 表单页图标资源
└── entry/src/main/resources               // 应用资源目录
    ├── base/element
    │   ├── color.json                     // 浅色主题颜色
    │   ├── string.json                    // 字符串资源
    │   └── float.json                     // 尺寸资源
    ├── base/media                         // 应用图标（桌面图标、分层图标）
    ├── base/profile
    │   ├── main_pages.json                // 页面路由配置
    │   └── backup_config.json             // 备份恢复配置
    ├── dark/element
    │   └── color.json                     // 深色主题颜色
    ├── en_US/element
    │   └── string.json                    // 英文字符串资源
    ├── zh_CN/element
    │   └── string.json                    // 中文字符串资源
    └── rawfile
        ├── data
        │   ├── zh_CN                      // 中文商品数据
        │   └── en_US                      // 英文商品数据
        └── images
            ├── zh_CN                      // 中文横幅图片
            └── en_US                      // 英文横幅图片
```
 
 
[]()[]()
#### 参考文档

[响应式布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout)
 
[三折叠设备未适配，页面出现错乱、重叠、拉伸、截断等异常情况](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-app-framework-multi-device-1)
 
[购物商城应用案例](https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/practice-purchase-app-architecture-v1-0000002077367333)
 
[@ohos.window (窗口)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-window)
 
[@ohos.arkui.UIContext (UIContext)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-uicontext)
 
[WaterFlow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow)
 
[Swiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper)
 
[GridRow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridrow)
 
[GridCol](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridcol)
 
[HdsNavigation (导航根视图容器)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdsnavigation)
 
[HdsTabs (底部页签)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdstabs)
 
[Scan Kit（统一扫码服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scan-kit-guide)
 
[拍照(ArkTS)](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-shooting)
 
[@ohos.display (屏幕属性)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display)
 
[@ohos.multimodalAwareness.motion (动作感知能力)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-awareness-motion)
 
[应用权限列表](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-permissions)
 
[@ohos.app.ability.ConfigurationConstant (环境变量相关的常量定义)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-configurationconstant)
 
 
[]()[]()
#### 示例代码

[一多适配实战案例示例代码](https://gitcode.com/scenario_samples/MultiDeviceShowcase)
