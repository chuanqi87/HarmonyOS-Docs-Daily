[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/theme-skinning)

[]()[]()   
# 设置应用内主题换肤
   
    
     []()[]()     
#### 概述
     
对于采用ArkTS开发的应用，提供了应用内组件的主题换肤功能，支持局部的深浅色切换及动态换肤。目前，该功能只支持设置应用内主题换肤，暂不支持在UIAbility或窗口层面进行主题设置，同时也不支持C-API和Node-API。
    
    
     []()[]()     
#### 自定义主题色
     
当应用需要使用换肤功能时，应自定义主题颜色。[CustomTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-theme#customtheme)用于自定义主题色的内容，其属性可选，仅需对需要修改的token字段赋值，其余token将继承系统默认颜色值，可参考[系统默认的token颜色值](#系统缺省token色值)。请参照以下示例自定义主题色：
     
```TypeScript
import { CustomColors, CustomTheme } from '@kit.ArkUI';

export class AppColors implements CustomColors {
  // 自定义主题色
  public brand: ResourceColor = '#FF75D9';
  // 使用$r，让一级警示色在深色和浅色模式下，设置为不同的颜色
  public warning: ResourceColor = $r('sys.color.ohos_id_color_warning');
}

export class AppTheme implements CustomTheme {
  public colors: AppColors = new AppColors();
}

export let gAppTheme: CustomTheme = new AppTheme();
```
    
    
     []()[]()     
#### 设置应用内组件自定义主题色
     
      
-        
若在页面入口处设置应用内组件自定义主题色，需确保在页面build前执行[ThemeControl](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-theme#themecontrol).[setDefaultTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-theme#setdefaulttheme)。
       
示例代码中，[onWillApplyTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-custom-component-lifecycle#onwillapplytheme12)回调函数用于使自定义组件获取当前生效的Theme对象。
       
```TypeScript
// Index.ets
import { Theme, ThemeControl } from '@kit.ArkUI';
import { gAppTheme } from './AppTheme';

// 在页面build前执行ThemeControl
ThemeControl.setDefaultTheme(gAppTheme);

@Entry
@Component
struct DisplayPage {
  @State menuItemColor: ResourceColor = $r('sys.color.background_primary');

  onWillApplyTheme(theme: Theme) {
    this.menuItemColor = theme.colors.backgroundPrimary;
  }

  build() {
    Column() {
      List({ space: 10 }) {
        ListItem() {
          Column({ space: '5vp' }) {
            Text('Color mode')
              .margin({ top: '5vp', left: '14fp' })
              .width('100%')
            Row() {
              Column() {
                Text('Light')
                  .fontSize('16fp')
                  .textAlign(TextAlign.Start)
                  .alignSelf(ItemAlign.Center)
                Radio({ group: 'light or dark', value: 'light' })
                  .checked(true)
              }
              .width('50%')

              Column() {
                Text('Dark')
                  .fontSize('16fp')
                  .textAlign(TextAlign.Start)
                  .alignSelf(ItemAlign.Center)
                Radio({ group: 'light or dark', value: 'dark' })
              }
              .width('50%')
            }
          }
          .width('100%')
          .height('90vp')
          .borderRadius('10vp')
          .backgroundColor(this.menuItemColor)
        }

        ListItem() {
          Column() {
            Text('Brightness')
              .width('100%')
              .margin({ top: '5vp', left: '14fp' })
            Slider({ value: 40, max: 100 })
          }
          .width('100%')
          .height('70vp')
          .borderRadius('10vp')
          .backgroundColor(this.menuItemColor)
        }

        ListItem() {
          Column() {
            Row() {
              Column({ space: '5vp' }) {
                Text('Touch sensitivity')
                  .fontSize('16fp')
                  .textAlign(TextAlign.Start)
                  .width('100%')
                Text('Increase the touch sensitivity of your screen' +
                  ' for use with screen protectors')
                  .fontSize('12fp')
                  .fontColor(Color.Blue)
                  .textAlign(TextAlign.Start)
                  .width('100%')
              }
              .alignSelf(ItemAlign.Center)
              .margin({ left: '14fp' })
              .width('75%')

              Toggle({ type: ToggleType.Switch, isOn: true })
                .margin({ right: '14fp' })
                .alignSelf(ItemAlign.Center)
            }
            .width('100%')
            .height('80vp')
          }
          .width('100%')
          .borderRadius('10vp')
          .backgroundColor(this.menuItemColor)
        }
        ListItem() {
          Column() {
            Text('Warning')
              .width('100%')
              .margin({ top: '5vp', left: '14fp' })
            Button('Text')
              .type(ButtonType.Capsule)
              .role(ButtonRole.ERROR)
              .width('40%')
          }
          .width('100%')
          .height('70vp')
          .borderRadius('10vp')
          .backgroundColor(this.menuItemColor)
        }
      }
    }
    .padding('10vp')
    .backgroundColor('#dcdcdc')
    .width('100%')
    .height('100%')
  }
}
```
      
      
-        
若在UIAbility中设置应用内组件自定义主题色，需在onWindowStageCreate()方法的windowStage.[loadContent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#loadcontent9)的完成时回调中调用[ThemeControl](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-theme#themecontrol).[setDefaultTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-theme#setdefaulttheme)，设置应用内组件的自定义主题色。
       
```TypeScript
// EntryAbility.ets
import {AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { window, CustomColors, ThemeControl } from '@kit.ArkUI';

class AppColors implements CustomColors {
  fontPrimary = 0xFFD53032;
  iconOnPrimary = 0xFFD53032;
  iconFourth = 0xFFD53032;
}

const abilityThemeColors = new AppColors();

export default class EntryAbility extends UIAbility {
  onCreate(want: Want, launchParam: AbilityConstant.LaunchParam) {
    hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onCreate');
  }

  onDestroy() {
    hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onDestroy');
  }

  onWindowStageCreate(windowStage: window.WindowStage) {
    // Main window is created, set main page for this ability
    hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onWindowStageCreate');

    windowStage.loadContent('pages/Index', (err, data) => {
      if (err.code) {
        hilog.error(0x0000, 'testTag', 'Failed to load the content. Cause: %{public}s', JSON.stringify(err) ?? '');
        return;
      }
      hilog.info(0x0000, 'testTag', 'Succeeded in loading the content. Data: %{public}s', JSON.stringify(data) ?? '');
      // 在onWindowStageCreate()方法中setDefaultTheme
      ThemeControl.setDefaultTheme({ colors: abilityThemeColors });
      hilog.info(0x0000, 'testTag', '%{public}s', 'ThemeControl.setDefaultTheme done');
    });
  }
}
```
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/wcuNBM_fQQOSOvJk7gRzgw/zh-cn_image_0000002834465011.png)
       
        ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/VRPpC5BrSeiqFpT_48EN7g/note_3.0-zh-cn.png)         
         
          
-            
当setDefaultTheme的参数为undefined时，会清除先前设置的自定义主题，默认token值对应的色值参考[系统缺省token色值](#系统缺省token色值)。
          
          
-            
setDefaultTheme需要在ArkUI初始化后即windowStage.loadContent的完成时回调中使用。
          
         
        
       
      
     
    
    
     []()[]()     
#### 设置应用局部页面自定义主题风格
     
通过设置[WithTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-with-theme)，将自定义主题Theme的配色应用于内部组件的默认样式。在WithTheme的作用范围内，组件的配色会根据Theme的配色进行调整。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/e6mjYS-wSQqJsOLRyX-onw/note_3.0-zh-cn.png)       
       
在自定义节点[BuilderNode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-buildernode)中使用[WithTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-with-theme)，为了确保显示效果正确，需手动传递系统环境变化事件，触发节点的全量更新，详细请参考BuilderNode系统环境变化更新[updateConfiguration](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-buildernode#updateconfiguration12)。
      
     
     
如示例所示，使用WithTheme({ theme: this.customTheme })可将作用域内组件的配色设置为自定义主题风格。后续可以通过更新this.customTheme来更换主题风格。[onWillApplyTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-custom-component-lifecycle#onwillapplytheme12)回调函数用于使自定义组件能够获取当前生效的Theme对象。
     
```TypeScript
import { CustomColors, CustomTheme, Theme } from '@kit.ArkUI';
import { common } from '@kit.AbilityKit';
// 请将$r('app.color.xxx')替换为实际资源文件
class AppColors implements CustomColors {
  public fontPrimary: ResourceColor = $r('app.color.brand_purple');
  public backgroundEmphasize: ResourceColor = $r('app.color.brand_purple');
}

class AppColorsSec implements CustomColors {
  public fontPrimary: ResourceColor = $r('app.color.brand');
  public backgroundEmphasize: ResourceColor = $r('app.color.brand');
}

class AppTheme implements CustomTheme {
  public colors: AppColors = new AppColors();
}

class AppThemeSec implements CustomTheme {
  public colors: AppColors = new AppColorsSec();
}

@Entry
@Component
struct DisplayPage1 {
  @State customTheme: CustomTheme = new AppTheme();
  // 请将$r('app.string.SetCustomThemeStyle')替换为实际资源文件，在本示例中该资源文件的value值为"设置应用局部页面自定义主题风格"
  @State message: ResourceStr = $r('app.string.SetCustomThemeStyle');
  count = 0;

  build() {
    WithTheme({ theme: this.customTheme }) {
      Row(){
        Column() {
          Text('WithTheme')
            .fontSize(30)
            .margin({bottom: 10})
          Text(this.message)
            .margin({bottom: 10})
          Button('change theme').onClick(() => {
            this.count++;
            if (this.count > 1) {
              this.count = 0;
            }
            switch (this.count) {
              case 0:
                this.customTheme = new AppTheme();
                break;
              case 1:
                this.customTheme = new AppThemeSec();
                break;
              default:
                break;
            }
          })
        }
        .width('100%')
      }
      .height('100%')
      .width('100%')
    }
  }
}
```
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/Yc3NxfaXSNi780cXLQ7TOw/zh-cn_image_0000002806145262.gif)
    
    
     []()[]()     
#### 设置应用页面局部深浅色
     
通过[WithTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-with-theme)可以设置三种颜色模式，跟随系统模式，浅色模式和深色模式。
     
在WithTheme的作用范围内，组件的样式资源值会根据指定的模式，读取对应的深浅色模式系统和应用资源值。这意味着，在WithTheme作用范围内，组件的配色会根据所指定的深浅模式进行调整。
     
如下面的示例所示，通过WithTheme({ colorMode: ThemeColorMode.DARK })，可以将作用范围内的组件设置为深色模式。
     
设置局部深浅色时，需要添加dark.json资源文件，深浅色模式才会生效。
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/5bjNYtTHT52hFpVE29OT1g/zh-cn_image_0000002834385019.png)
     
dark.json数据示例：
     
```ts
  {
    "color": [
      {
        "name": "start_window_background",
        "value": "#000000"
      }
    ]
  }
```
     
```TypeScript
import { ThemeControl } from '@kit.ArkUI';

ThemeControl.setDefaultTheme(undefined);

@Entry
@Component
struct DisplayPage3 {
  @State message: string = 'Hello World';
  @State colorMode: ThemeColorMode = ThemeColorMode.DARK;

  build() {
    WithTheme({ colorMode: this.colorMode }) {
      Row() {
        Column() {
          Text(this.message)
            .fontSize(50)
            .fontWeight(FontWeight.Bold)
          Button('Switch ColorMode').onClick(() => {
            if (this.colorMode === ThemeColorMode.LIGHT) {
              this.colorMode = ThemeColorMode.DARK;
            } else if (this.colorMode === ThemeColorMode.DARK) {
              this.colorMode = ThemeColorMode.LIGHT;
            }
          })
        }
        .width('100%')
      }
      .backgroundColor($r('sys.color.background_primary'))
      .height('100%')
      // 扩展安全区，实现沉浸式深浅色变更效果
      .expandSafeArea(
        [SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.END, SafeAreaEdge.BOTTOM, SafeAreaEdge.START])
    }
  }
}
```
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/OaORujHlRqGwlL-ExsOFNQ/zh-cn_image_0000002805985326.png)
    
    
     []()[]()     
#### 系统缺省token色值
     
      
               
          | Token          | 场景类别          | Light          | 说明          | Dark          | 说明        
                      
          | theme.colors.brand          | 品牌色          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/EssmFCslSL-utynP6SmTYg/zh-cn_image_0000002834465013.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/gP5i7iPgRjuXGR-HT1rUNA/zh-cn_image_0000002806145264.png)        
        
          | theme.colors.warning          | 一级警示色          | #ffe84026          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/L2P1l5KXQHy46kMNsLPn6Q/zh-cn_image_0000002834385021.png)          | #ffd94838          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/py_9PuGWTL6zj303cVmCHw/zh-cn_image_0000002805985328.png)        
        
          | theme.colors.alert          | 二级警示色          | #ffed6f21          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/iEgJb3kpQeu60RWlwEHQng/zh-cn_image_0000002834465015.png)          | #ffdb6b42          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/sf0n5hrmRImGKoYBs4XxSg/zh-cn_image_0000002806145266.png)        
        
          | theme.colors.confirm          | 确认色          | #ff64bb5c          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/WioapZMJRpqt8-skso9VgQ/zh-cn_image_0000002834385023.png)          | #ff5be854          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/Zk_WAuawRMCcEEgemRmDSw/zh-cn_image_0000002805985330.png)        
        
          | theme.colors.fontPrimary          | 一级文本          | #e5000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/9uHWrY49SmaKvjxqhrcg5g/zh-cn_image_0000002834465017.png)          | #e5ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/-U2P-eAqQli0bq2nIrOTTw/zh-cn_image_0000002806145268.png)        
        
          | theme.colors.fontSecondary          | 二级文本          | #99000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/a9vi26aOSn2UbL_l-cvBUg/zh-cn_image_0000002834385025.png)          | #99ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/DEzHZCUuSkiWQMxUMNi2Fg/zh-cn_image_0000002805985332.png)        
        
          | theme.colors.fontTertiary          | 三级文本          | #66000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/khYuD-8STpSR6WbU1mFYrA/zh-cn_image_0000002834465019.png)          | #66ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/-szyxNn3QMSvgiwYREQBFA/zh-cn_image_0000002806145270.png)        
        
          | theme.colors.fontFourth          | 四级文本          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/5pWsa346SzG1XdUMS4HHgQ/zh-cn_image_0000002834385027.png)          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/duZpYyD4R1eXV7zJdb4VlA/zh-cn_image_0000002805985334.png)        
        
          | theme.colors.fontEmphasize          | 高亮文本          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/YYx2kWumSjq1-r2vlTnVXQ/zh-cn_image_0000002834465013.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/MI35CfkBQCKCe5uU3-8ohA/zh-cn_image_0000002806145264.png)        
        
          | theme.colors.fontOnPrimary          | 一级文本反色          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/R0KvcbcoQCie4-ltMkf1hA/zh-cn_image_0000002834465021.png)          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/VkTRCNb8RsyF2yqMWmpgqQ/zh-cn_image_0000002806145272.png)        
        
          | theme.colors.fontOnSecondary          | 二级文本反色          | #99ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/gcOdzbHTRbGQCZesisrLnw/zh-cn_image_0000002805985332.png)          | #99000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/pzaulfZQSmS_MDXqfinBrg/zh-cn_image_0000002834385025.png)        
        
          | theme.colors.fontOnTertiary          | 三级文本反色          | #66ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/7oJfUQd3QTqy3YdyHHn1sA/zh-cn_image_0000002806145270.png)          | #66000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/8i983CEkSTyFICmJ6dktlQ/zh-cn_image_0000002834465019.png)        
        
          | theme.colors.fontOnFourth          | 四级文本反色          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/UXvSTN43Qmug1BBUIB_QSg/zh-cn_image_0000002805985334.png)          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/2Yq8qtWiRR6cuDR76Y_r-g/zh-cn_image_0000002834385027.png)        
        
          | theme.colors.iconPrimary          | 一级图标          | #e5000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/pxxmCigSRZaqKuhyrCg98g/zh-cn_image_0000002834465017.png)          | #e5ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/zO6kODyARduepLUN9wZBew/zh-cn_image_0000002806145268.png)        
        
          | theme.colors.iconSecondary          | 二级图标          | #99000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/hCV2FN7_R5icTZPpkqRrZA/zh-cn_image_0000002834385025.png)          | #99ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/S86K_JObTeKf9fZFnx7glg/zh-cn_image_0000002805985332.png)        
        
          | theme.colors.iconTertiary          | 三级图标          | #66000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/CPJj9gY-TU-9xBLBWvvYEw/zh-cn_image_0000002834465019.png)          | #66ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/1WN7EIa5ScO0BmD1i6_Sbw/zh-cn_image_0000002806145270.png)        
        
          | theme.colors.iconFourth          | 四级图标          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/2J_PkKboRVaJAxKFpOi_Bg/zh-cn_image_0000002834385027.png)          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/ZK_15lbyTYSFVVzTHE2Yzw/zh-cn_image_0000002805985334.png)        
        
          | theme.colors.iconEmphasize          | 高亮图标          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/ljYktefBSgKbvJBHs8SgBA/zh-cn_image_0000002834465013.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/hY41pYxVTX2yeKkG47HDMw/zh-cn_image_0000002806145264.png)        
        
          | theme.colors.iconSubEmphasize          | 高亮辅助图标          | #660a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/_Tyfw2vmRMe3ujuiPyV-Fw/zh-cn_image_0000002834385029.png)          | #66317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/0Si2W-JjQv2JybmLpnfuNQ/zh-cn_image_0000002805985336.png)        
        
          | theme.colors.iconOnPrimary          | 一级图标反色          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/otNCwKNaSt-LZUKs3jLgsA/zh-cn_image_0000002834465021.png)          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/gnPWM8ozQmOZ5BQv0pipSA/zh-cn_image_0000002806145272.png)        
        
          | theme.colors.iconOnSecondary          | 二级图标反色          | #99ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/Lhdgp7ppT96UJZJ_TDjqrw/zh-cn_image_0000002805985332.png)          | #99000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/1XvRpQthSIOuBI3sN7l_tw/zh-cn_image_0000002834385025.png)        
        
          | theme.colors.iconOnTertiary          | 三级图标反色          | #66ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/G78cld0BQ7apO42bOvwtfg/zh-cn_image_0000002806145270.png)          | #66000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/KPkYPIsoTm2bXx-29pmUcQ/zh-cn_image_0000002834465019.png)        
        
          | theme.colors.iconOnFourth          | 四级图标反色          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/maFs84L4TM6yLuAou50NHQ/zh-cn_image_0000002805985334.png)          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/ozusd71bSESoj9ElEBXfgQ/zh-cn_image_0000002834385027.png)        
        
          | theme.colors.backgroundPrimary          | 一级背景（实色/不透明色）          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/gXrD7KjZSDWLjI8yr_oeBw/zh-cn_image_0000002834465021.png)          | #ffe5e5e5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/p3xUuCO8QAW18vHrYE1kWw/zh-cn_image_0000002834465023.png)        
        
          | theme.colors.backgroundSecondary          | 二级背景（实色/不透明色）          | #fff1f3f5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/pTrfKkbdR4e-DPDVi1fIWg/zh-cn_image_0000002806145274.png)          | #ff191a1c          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/KjGx4wpyROimsKkweyWdWQ/zh-cn_image_0000002834385031.png)        
        
          | theme.colors.backgroundTertiary          | 三级背景（实色/不透明色）          | #ffe5e5ea          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/oevDfUyWShGVuL2SwpK-kQ/zh-cn_image_0000002805985338.png)          | #ff202224          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/ewIYW0tKSKOxHzWb9oQfdQ/zh-cn_image_0000002834465025.png)        
        
          | theme.colors.backgroundFourth          | 四级背景（实色/不透明色）          | #ffd1d1d6          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/gNufxK9jRiKtsK5dEXunCQ/zh-cn_image_0000002806145276.png)          | #ff2e3033          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/hA3SQWfbRGCT314MkDVW9A/zh-cn_image_0000002834385033.png)        
        
          | theme.colors.backgroundEmphasize          | 高亮背景（实色/不透明色）          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/uRIHZg72SOiflLw5SyLDGw/zh-cn_image_0000002834465013.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/tk-30JIdTqKc7ob4XMTlig/zh-cn_image_0000002806145264.png)        
        
          | theme.colors.compForegroundPrimary          | 前背景          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/75qDPdH6R5eozegH5L8phQ/zh-cn_image_0000002806145272.png)          | #ffe5e5e5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/kCNk718KSGusCH9Oa7MbWQ/zh-cn_image_0000002834465023.png)        
        
          | theme.colors.compBackgroundPrimary          | 白色背景          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/EQWXmFRbT9qQ7LRi-VVRtw/zh-cn_image_0000002834465021.png)          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/sA7KoCMxQyePVx7gx60vOg/zh-cn_image_0000002834465021.png)        
        
          | theme.colors.compBackgroundPrimaryTran          | 白色透明背景          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/EmkkP6hrQv-EtqPy8pQDZA/zh-cn_image_0000002834465021.png)          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/VLC3C2tLSeSVLiFKDTg2xg/zh-cn_image_0000002805985334.png)        
        
          | theme.colors.compBackgroundPrimaryContrary          | 常亮背景          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/oRe9ElhjRfSZr9QsWiBz_A/zh-cn_image_0000002834465021.png)          | #ffe5e5e5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/lPon80U0SHKaEymwxPFq1Q/zh-cn_image_0000002834465023.png)        
        
          | theme.colors.compBackgroundGray          | 灰色背景          | #fff1f3f5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/WQSbuWfBRPGgVsQPZ9ARUQ/zh-cn_image_0000002806145274.png)          | #ffe5e5ea          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/ynAjEkkzTySmTmkS8poNMg/zh-cn_image_0000002805985338.png)        
        
          | theme.colors.compBackgroundSecondary          | 二级背景          | #19000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/0gui8bx5TCmHHzQpbus4Mg/zh-cn_image_0000002805985340.png)          | #19ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/6GtrVpgwQiWqQbEhO1Mgzg/zh-cn_image_0000002834465027.png)        
        
          | theme.colors.compBackgroundTertiary          | 三级背景          | #0c000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/BFWbQ8A-S56NVxm2sbngow/zh-cn_image_0000002806145278.png)          | #0cffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/5LV2pixDR_-XVnHEYImrHg/zh-cn_image_0000002834385035.png)        
        
          | theme.colors.compBackgroundEmphasize          | 高亮背景          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/2O6-dhJXQUiOI609P6_E7w/zh-cn_image_0000002834465013.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/8-GZscK5T_WV-OnyQWUuhQ/zh-cn_image_0000002806145264.png)        
        
          | theme.colors.compBackgroundNeutral          | 黑色中性高亮背景          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/vp9IaQ6-RLmqypcSV5v22A/zh-cn_image_0000002806145272.png)          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/xpubdrQySOuH_e1gaj4i5A/zh-cn_image_0000002834465021.png)        
        
          | theme.colors.compEmphasizeSecondary          | 20%高亮背景          | #330a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/Kw81OngZRS6o8vqqmI1x9g/zh-cn_image_0000002805985342.png)          | #33317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/wUuS-1HhSe2b1w2lkrJrwQ/zh-cn_image_0000002834465029.png)        
        
          | theme.colors.compEmphasizeTertiary          | 10%高亮背景          | #190a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/cQv9Zf6kS_qyIIxSxn1CTQ/zh-cn_image_0000002806145280.png)          | #19317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/JQIfUUp7Sl2NZ__-VOKbqg/zh-cn_image_0000002834385037.png)        
        
          | theme.colors.compDivider          | 分割线颜色          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/IIHcp3XpTwCeojRdtWUAzA/zh-cn_image_0000002834385027.png)          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/XuioBwOlQwa_y7-6lTP2uA/zh-cn_image_0000002805985334.png)        
        
          | theme.colors.compCommonContrary          | 通用反色          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/c3YJgch_RG2EE3uTS5ImEw/zh-cn_image_0000002834465021.png)          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/xLKoe7jnSdyJQHuofk4obw/zh-cn_image_0000002806145272.png)        
        
          | theme.colors.compBackgroundFocus          | 获焦态背景色          | #fff1f3f5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/9cnNMH8jQqixPcDg7PM1mw/zh-cn_image_0000002806145274.png)          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/REG1LBHbR4Sjc15gAB6R3Q/zh-cn_image_0000002806145272.png)        
        
          | theme.colors.compFocusedPrimary          | 获焦态一级反色          | #e5000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/a21pjEPmRJ-tinMAmRiYMQ/zh-cn_image_0000002834465017.png)          | #e5ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/lE-Gg5_aT8iv8tt5k2A-xA/zh-cn_image_0000002806145268.png)        
        
          | theme.colors.compFocusedSecondary          | 获焦态二级反色          | #99000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/yfWBjL3PQZuRmbhwqz5XQQ/zh-cn_image_0000002834385025.png)          | #99ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/uqSs18a1TL6o94msl2-R3A/zh-cn_image_0000002805985332.png)        
        
          | theme.colors.compFocusedTertiary          | 获焦态三级反色          | #66000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/lwP_TZ43QPuX7T8fbPT_mQ/zh-cn_image_0000002834465019.png)          | #66ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/kVmFi_BXR6-bUtkfa-hTow/zh-cn_image_0000002806145270.png)        
        
          | theme.colors.interactiveHover          | 通用悬停交互式颜色          | #0c000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/ucfGbj6UQMWYDzqTCrkjbw/zh-cn_image_0000002806145278.png)          | #0cffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/7JYux_zjRbOdYqryKn_Uwg/zh-cn_image_0000002834385035.png)        
        
          | theme.colors.interactivePressed          | 通用按压交互式颜色          | #19000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/sle7aL_jSp69lwzPZ1UM9A/zh-cn_image_0000002805985340.png)          | #19ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/tHeglfUdSs-_kaq7cth5sA/zh-cn_image_0000002834465027.png)        
        
          | theme.colors.interactiveFocus          | 通用获焦交互式颜色          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/lVKVr91qQoyT8Wr4xEnNMg/zh-cn_image_0000002834465013.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/xS83XHOfTNCqYrBfeREtyQ/zh-cn_image_0000002806145264.png)        
        
          | theme.colors.interactiveActive          | 通用激活交互式颜色          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/h0dWJ7rnRymYsTbK48vXrQ/zh-cn_image_0000002834465013.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/n2T1Hzs0QSuVth6MqkVuMg/zh-cn_image_0000002806145264.png)        
        
          | theme.colors.interactiveSelect          | 通用选择交互式颜色          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/vIrQyRjDQ5yaxav34iDZPg/zh-cn_image_0000002834385027.png)          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/ywbyanMoRDCtjx6cNM5_TQ/zh-cn_image_0000002805985334.png)        
        
          | theme.colors.interactiveClick          | 通用点击交互式颜色          | #19000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/kcu-oKcMR3yoPGgZuiIzDA/zh-cn_image_0000002805985340.png)          | #19ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/JfaUj3kZTqWzUWmz8CAu2Q/zh-cn_image_0000002834465027.png)        
             
     
     
各个token色值可影响的组件可参考[Colors](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-theme#colors)接口说明。
