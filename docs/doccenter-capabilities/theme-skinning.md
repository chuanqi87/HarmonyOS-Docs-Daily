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
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/5WtvTuAoRXeT2qovIn6m6w/zh-cn_image_0000002821756857.png)
       
        ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/p1McbHJrQnmWeqAb0YlQXQ/note_3.0-zh-cn.png)         
         
          
-            
当setDefaultTheme的参数为undefined时，会清除先前设置的自定义主题，默认token值对应的色值参考[系统缺省token色值](#系统缺省token色值)。
          
          
-            
setDefaultTheme需要在ArkUI初始化后即windowStage.loadContent的完成时回调中使用。
          
         
        
       
      
     
    
    
     []()[]()     
#### 设置应用局部页面自定义主题风格
     
通过设置[WithTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-with-theme)，将自定义主题Theme的配色应用于内部组件的默认样式。在WithTheme的作用范围内，组件的配色会根据Theme的配色进行调整。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/WSuT8w86SdGDWbJE-1eeRg/note_3.0-zh-cn.png)       
       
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
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/YklyRshPROGprOQGBJElYw/zh-cn_image_0000002793036920.gif)
    
    
     []()[]()     
#### 设置应用页面局部深浅色
     
通过[WithTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-with-theme)可以设置三种颜色模式，跟随系统模式，浅色模式和深色模式。
     
在WithTheme的作用范围内，组件的样式资源值会根据指定的模式，读取对应的深浅色模式系统和应用资源值。这意味着，在WithTheme作用范围内，组件的配色会根据所指定的深浅模式进行调整。
     
如下面的示例所示，通过WithTheme({ colorMode: ThemeColorMode.DARK })，可以将作用范围内的组件设置为深色模式。
     
设置局部深浅色时，需要添加dark.json资源文件，深浅色模式才会生效。
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/acwHYY9GRSmryjsABluLzw/zh-cn_image_0000002792876950.png)
     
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
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/5A5P0f-OSB2led8gm5FXwg/zh-cn_image_0000002821836853.png)
    
    
     []()[]()     
#### 系统缺省token色值
     
      
               
          | Token          | 场景类别          | Light          | 说明          | Dark          | 说明        
                      
          | theme.colors.brand          | 品牌色          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/skSPrpdOQWy3KNo41m-thA/zh-cn_image_0000002821756859.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/_TNtmknpTjWmKELhB6Nz5w/zh-cn_image_0000002793036922.png)        
        
          | theme.colors.warning          | 一级警示色          | #ffe84026          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/ZYwcN6S4R5eXoftogXhHmQ/zh-cn_image_0000002792876952.png)          | #ffd94838          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/ii3HsMTtRcShy7oyS7NHlA/zh-cn_image_0000002821836855.png)        
        
          | theme.colors.alert          | 二级警示色          | #ffed6f21          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/3DBfvWA8R2OERU9e3vKgpg/zh-cn_image_0000002821756861.png)          | #ffdb6b42          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/Tf8AuZeQSY2pt6dfS7n0bA/zh-cn_image_0000002793036924.png)        
        
          | theme.colors.confirm          | 确认色          | #ff64bb5c          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/jCkZ2LlSQaCoSWgOgPNR6w/zh-cn_image_0000002792876954.png)          | #ff5be854          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/slf9z1nASYiRbUxYi-ZEWg/zh-cn_image_0000002821836857.png)        
        
          | theme.colors.fontPrimary          | 一级文本          | #e5000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/czOqFZ2vSaO5fdo4uW3FXg/zh-cn_image_0000002821756863.png)          | #e5ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/onD8CAAiQ8aZf5B7ih6ZyA/zh-cn_image_0000002793036926.png)        
        
          | theme.colors.fontSecondary          | 二级文本          | #99000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/H-IUFiqPTGe3v2LH0DvQaQ/zh-cn_image_0000002792876956.png)          | #99ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/FgY1JnnYSrSvRNFsm8f5-Q/zh-cn_image_0000002821836859.png)        
        
          | theme.colors.fontTertiary          | 三级文本          | #66000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/GFV2qXUkTIGCgvVjGP1clA/zh-cn_image_0000002821756865.png)          | #66ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/hmq5YlUySc2La6KwNvLcKw/zh-cn_image_0000002793036928.png)        
        
          | theme.colors.fontFourth          | 四级文本          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/GD3UFCDFQP2mL7EwDORGBg/zh-cn_image_0000002792876958.png)          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/_-yWSPnbRe2eKfQ1VROmZw/zh-cn_image_0000002821836861.png)        
        
          | theme.colors.fontEmphasize          | 高亮文本          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/p8eW4H2ySr2gWCrxxuSiCw/zh-cn_image_0000002821756859.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/2V7ZmMipTHCR6iM5x4P1aQ/zh-cn_image_0000002793036922.png)        
        
          | theme.colors.fontOnPrimary          | 一级文本反色          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/hBhl2O0LRTufx2WDNv9g2Q/zh-cn_image_0000002821756867.png)          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/k1grIiUDR-enpIOe7V5N3g/zh-cn_image_0000002793036930.png)        
        
          | theme.colors.fontOnSecondary          | 二级文本反色          | #99ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/MaywJuoBRVmxXDeRWcySHw/zh-cn_image_0000002821836859.png)          | #99000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/IiRZ9PqHT8qUZGaJ8OgrTQ/zh-cn_image_0000002792876956.png)        
        
          | theme.colors.fontOnTertiary          | 三级文本反色          | #66ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/eh7N17XbQMSlaMtIwurbgA/zh-cn_image_0000002793036928.png)          | #66000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/TUl2MFTCQna8PJq3pXZ6gw/zh-cn_image_0000002821756865.png)        
        
          | theme.colors.fontOnFourth          | 四级文本反色          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/9c2qePFqQXGvUeC-j4Ua9A/zh-cn_image_0000002821836861.png)          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/6-uLevLbSKuN61Wn6Psi-Q/zh-cn_image_0000002792876958.png)        
        
          | theme.colors.iconPrimary          | 一级图标          | #e5000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/6ffk6B5eQROH7laT2bY_vA/zh-cn_image_0000002821756863.png)          | #e5ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/k0aH44QHRFakLKIIdwG5fQ/zh-cn_image_0000002793036926.png)        
        
          | theme.colors.iconSecondary          | 二级图标          | #99000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/FcSik-0_QnawfwGDrY_PEw/zh-cn_image_0000002792876956.png)          | #99ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/-CnR8UtfQHG6YfQt6qygfw/zh-cn_image_0000002821836859.png)        
        
          | theme.colors.iconTertiary          | 三级图标          | #66000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/0mDYODO2T56KiNSstJxFzg/zh-cn_image_0000002821756865.png)          | #66ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/3_EuCR1_QKOunRQl_kBiUg/zh-cn_image_0000002793036928.png)        
        
          | theme.colors.iconFourth          | 四级图标          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/MGN12zT-R_2Stf4sl4n3-w/zh-cn_image_0000002792876958.png)          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/vN6oC_dsRwuGMdYLTMsREg/zh-cn_image_0000002821836861.png)        
        
          | theme.colors.iconEmphasize          | 高亮图标          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/XSN2pr_ZSHyJ_gE2g7Ng6w/zh-cn_image_0000002821756859.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/oBJbNNE3SpmuD5wy3KhWUA/zh-cn_image_0000002793036922.png)        
        
          | theme.colors.iconSubEmphasize          | 高亮辅助图标          | #660a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/Bvqg3dTGRtSO1btveBJEJw/zh-cn_image_0000002792876960.png)          | #66317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/E2NgkXM3TLar02bCBEX-Dg/zh-cn_image_0000002821836865.png)        
        
          | theme.colors.iconOnPrimary          | 一级图标反色          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/vrHrQ0qETrSMhXOtKQ7mlQ/zh-cn_image_0000002821756867.png)          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/K_Bfnj1xTeW6QgEUtD6etA/zh-cn_image_0000002793036930.png)        
        
          | theme.colors.iconOnSecondary          | 二级图标反色          | #99ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/dIp_rHO3QBedHiFO_X3zIw/zh-cn_image_0000002821836859.png)          | #99000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/R16ISkgdTymAjti-MQNnUg/zh-cn_image_0000002792876956.png)        
        
          | theme.colors.iconOnTertiary          | 三级图标反色          | #66ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/T77Vuv9UTK6-PasALSd-oA/zh-cn_image_0000002793036928.png)          | #66000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/xbW3ePpQTymXnVJAjpfqHQ/zh-cn_image_0000002821756865.png)        
        
          | theme.colors.iconOnFourth          | 四级图标反色          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/bQBXJd_7Q1OlI7yd1GJMPQ/zh-cn_image_0000002821836861.png)          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/6KOeZ6UWQxeIpCQ8jV5Jbg/zh-cn_image_0000002792876958.png)        
        
          | theme.colors.backgroundPrimary          | 一级背景（实色/不透明色）          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/kRcSnjF8QKyVy0Mw7XzHrg/zh-cn_image_0000002821756867.png)          | #ffe5e5e5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/5KxmEyAQSiWQzeamE6Sd0Q/zh-cn_image_0000002821756869.png)        
        
          | theme.colors.backgroundSecondary          | 二级背景（实色/不透明色）          | #fff1f3f5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/vn0R6JdrSvCRTW3Rkjiiew/zh-cn_image_0000002793036932.png)          | #ff191a1c          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/X57IimJdRFqQgdhu4Uu68g/zh-cn_image_0000002792876962.png)        
        
          | theme.colors.backgroundTertiary          | 三级背景（实色/不透明色）          | #ffe5e5ea          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/fbQ75Op9Ste5lZZicmhFkQ/zh-cn_image_0000002821836867.png)          | #ff202224          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/ZHkotVD8RSS8ZZIqx8P1xA/zh-cn_image_0000002821756871.png)        
        
          | theme.colors.backgroundFourth          | 四级背景（实色/不透明色）          | #ffd1d1d6          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/beW1YS3MRDa9Cfbb8NSmIQ/zh-cn_image_0000002793036934.png)          | #ff2e3033          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/I0lQbpSUSOWNnCocXmDWQQ/zh-cn_image_0000002792876964.png)        
        
          | theme.colors.backgroundEmphasize          | 高亮背景（实色/不透明色）          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/_lcsfNqnRAeH-dIZ_H0JZA/zh-cn_image_0000002821756859.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/otvjV3UWR1iCt1ApJkDC2w/zh-cn_image_0000002793036922.png)        
        
          | theme.colors.compForegroundPrimary          | 前背景          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/7h23WbKnQk2kTBDHKYREHg/zh-cn_image_0000002793036930.png)          | #ffe5e5e5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/k-_NumlARZ-MZ7rGH5oECA/zh-cn_image_0000002821756869.png)        
        
          | theme.colors.compBackgroundPrimary          | 白色背景          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/dVR4ndQMTtmoOFgIz8n2Ig/zh-cn_image_0000002821756867.png)          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/VhHjxDZmRB2gnPmVFu5NlQ/zh-cn_image_0000002821756867.png)        
        
          | theme.colors.compBackgroundPrimaryTran          | 白色透明背景          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/4sMN9vL-TD6tN2408_z3Iw/zh-cn_image_0000002821756867.png)          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/yR92cAuHTNOsXviUjqsojA/zh-cn_image_0000002821836861.png)        
        
          | theme.colors.compBackgroundPrimaryContrary          | 常亮背景          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/pWKA-ZIFTxujzVdQxEzLGg/zh-cn_image_0000002821756867.png)          | #ffe5e5e5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/pSkDbyHvTo6HavageiV7WA/zh-cn_image_0000002821756869.png)        
        
          | theme.colors.compBackgroundGray          | 灰色背景          | #fff1f3f5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/-7MXz3_rQCS9H7WDV_s0HA/zh-cn_image_0000002793036932.png)          | #ffe5e5ea          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/G55AaMr-S5-5pLwG6KbbJA/zh-cn_image_0000002821836867.png)        
        
          | theme.colors.compBackgroundSecondary          | 二级背景          | #19000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/xj6rWSQqRDyr7SDu7R-qiw/zh-cn_image_0000002821836869.png)          | #19ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/wMuKLdiGQ8yjhhAxBTPOqw/zh-cn_image_0000002821756873.png)        
        
          | theme.colors.compBackgroundTertiary          | 三级背景          | #0c000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/Wh5HZpD6SbWh6gN0gQGGUg/zh-cn_image_0000002793036936.png)          | #0cffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/AlaiiYWVSSmHC_ht26QdSg/zh-cn_image_0000002792876966.png)        
        
          | theme.colors.compBackgroundEmphasize          | 高亮背景          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/pCEke4_TQUWE3Cqbbv9L0g/zh-cn_image_0000002821756859.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/dJG8NT9fTiOy0IS1IWgiVQ/zh-cn_image_0000002793036922.png)        
        
          | theme.colors.compBackgroundNeutral          | 黑色中性高亮背景          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/0NNVnSrLT3eEDooN9sdAjA/zh-cn_image_0000002793036930.png)          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/wZpA8ZvpSJqY04oXJ1sCug/zh-cn_image_0000002821756867.png)        
        
          | theme.colors.compEmphasizeSecondary          | 20%高亮背景          | #330a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/HVn5JiMdQa-v_Fsz75O8Zg/zh-cn_image_0000002821836871.png)          | #33317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/aCstD2ppTIi8dAYNzI7qjw/zh-cn_image_0000002821756875.png)        
        
          | theme.colors.compEmphasizeTertiary          | 10%高亮背景          | #190a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/UjmDvurWRWisruify2eUYQ/zh-cn_image_0000002793036938.png)          | #19317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/NcgL1kb6SxqBGgCEOfB9lA/zh-cn_image_0000002792876968.png)        
        
          | theme.colors.compDivider          | 分割线颜色          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/VjPgzSLYQ56Wvz2HZRIOvA/zh-cn_image_0000002792876958.png)          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/WgNhSg6aS-a1GMJwq5nVAw/zh-cn_image_0000002821836861.png)        
        
          | theme.colors.compCommonContrary          | 通用反色          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/C03d_LUZRpCHVpImR2Akrg/zh-cn_image_0000002821756867.png)          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/yvzi4_xxSLCiK2JYSUpZjg/zh-cn_image_0000002793036930.png)        
        
          | theme.colors.compBackgroundFocus          | 获焦态背景色          | #fff1f3f5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/K5xdkfiJSGW-JCaICwQcCw/zh-cn_image_0000002793036932.png)          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/TQ3AjLkYQaGyu30ZfncZCg/zh-cn_image_0000002793036930.png)        
        
          | theme.colors.compFocusedPrimary          | 获焦态一级反色          | #e5000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/fdbZ5IElTHKYzBCvocU6bg/zh-cn_image_0000002821756863.png)          | #e5ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/_M0s3fZQQSafmygixDRfyg/zh-cn_image_0000002793036926.png)        
        
          | theme.colors.compFocusedSecondary          | 获焦态二级反色          | #99000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/4K_dbzpZQVitvwhH66fcBw/zh-cn_image_0000002792876956.png)          | #99ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/EJGHG2LHRw6qiD15IqbHXA/zh-cn_image_0000002821836859.png)        
        
          | theme.colors.compFocusedTertiary          | 获焦态三级反色          | #66000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/NsLyLJImRMSVAOCduep4ig/zh-cn_image_0000002821756865.png)          | #66ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/MMMnyxpNQQegBjL2N87gqA/zh-cn_image_0000002793036928.png)        
        
          | theme.colors.interactiveHover          | 通用悬停交互式颜色          | #0c000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/lYmml_fNQ2KmBjXwk4a0fQ/zh-cn_image_0000002793036936.png)          | #0cffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/b3YRNnZyS2OO3g3U_xQIRQ/zh-cn_image_0000002792876966.png)        
        
          | theme.colors.interactivePressed          | 通用按压交互式颜色          | #19000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/-lYPehV7QzOpxfThyjflGQ/zh-cn_image_0000002821836869.png)          | #19ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/QP6ljs27SWaaU6V5JyjkXA/zh-cn_image_0000002821756873.png)        
        
          | theme.colors.interactiveFocus          | 通用获焦交互式颜色          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/nj679-xjSGig4jgJVIFabA/zh-cn_image_0000002821756859.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/XZ_QnHCoQDGH7p0mySZzHA/zh-cn_image_0000002793036922.png)        
        
          | theme.colors.interactiveActive          | 通用激活交互式颜色          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/l1cD7fviTqu8C0ELVDT-AA/zh-cn_image_0000002821756859.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/QdXM7BzmSPuNugFpb1dGSw/zh-cn_image_0000002793036922.png)        
        
          | theme.colors.interactiveSelect          | 通用选择交互式颜色          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/gaS_w2trQFGFjP0x-zMJjA/zh-cn_image_0000002792876958.png)          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/pRP3_4blQI28coJbCMToHQ/zh-cn_image_0000002821836861.png)        
        
          | theme.colors.interactiveClick          | 通用点击交互式颜色          | #19000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/1u4w1clBRXqG4hOC3Ph7TQ/zh-cn_image_0000002821836869.png)          | #19ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/NWbWSfBSR8qUPTuD696VAg/zh-cn_image_0000002821756873.png)        
             
     
     
各个token色值可影响的组件可参考[Colors](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-theme#colors)接口说明。
