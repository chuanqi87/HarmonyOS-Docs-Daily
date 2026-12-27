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
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/t-Mt1SyARpiM4ZhnGPvmww/zh-cn_image_0000002843777691.png)
       
        ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/CkpmuIR6SiSDZ8OY-pzDEg/note_3.0-zh-cn.png)         
         
          
-            
当setDefaultTheme的参数为undefined时，会清除先前设置的自定义主题，默认token值对应的色值参考[系统缺省token色值](#系统缺省token色值)。
          
          
-            
setDefaultTheme需要在ArkUI初始化后即windowStage.loadContent的完成时回调中使用。
          
         
        
       
      
     
    
    
     []()[]()     
#### 设置应用局部页面自定义主题风格
     
通过设置[WithTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-with-theme)，将自定义主题Theme的配色应用于内部组件的默认样式。在WithTheme的作用范围内，组件的配色会根据Theme的配色进行调整。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/MoIm-7zCSla6Jl4OOKqz_w/note_3.0-zh-cn.png)       
       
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
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/MFaycp-RQ32NbmEVubrBmA/zh-cn_image_0000002815737902.gif)
    
    
     []()[]()     
#### 设置应用页面局部深浅色
     
通过[WithTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-with-theme)可以设置三种颜色模式，跟随系统模式，浅色模式和深色模式。
     
在WithTheme的作用范围内，组件的样式资源值会根据指定的模式，读取对应的深浅色模式系统和应用资源值。这意味着，在WithTheme作用范围内，组件的配色会根据所指定的深浅模式进行调整。
     
如下面的示例所示，通过WithTheme({ colorMode: ThemeColorMode.DARK })，可以将作用范围内的组件设置为深色模式。
     
设置局部深浅色时，需要添加dark.json资源文件，深浅色模式才会生效。
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/GbsWd2W7SIqJ0uwAAmi77Q/zh-cn_image_0000002815577932.png)
     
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
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/MwFG3LqKRruHvV5qggFvAg/zh-cn_image_0000002843857675.png)
    
    
     []()[]()     
#### 系统缺省token色值
     
      
               
          | Token          | 场景类别          | Light          | 说明          | Dark          | 说明        
                      
          | theme.colors.brand          | 品牌色          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/Ixzxm4EkSm-GZvTSRVVaJQ/zh-cn_image_0000002843777693.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/RKIcv3BgTy2w9raq-zaFRg/zh-cn_image_0000002815737904.png)        
        
          | theme.colors.warning          | 一级警示色          | #ffe84026          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/y9XVnFMgQ2CYBMHSTo7IeA/zh-cn_image_0000002815577934.png)          | #ffd94838          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/C9EkWDLCQciegoUlp1nKnA/zh-cn_image_0000002843857677.png)        
        
          | theme.colors.alert          | 二级警示色          | #ffed6f21          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/9C_u6VZVSSasOMjZP8cYTA/zh-cn_image_0000002843777695.png)          | #ffdb6b42          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/KYGLbBZCQae62YGrRGYdzA/zh-cn_image_0000002815737906.png)        
        
          | theme.colors.confirm          | 确认色          | #ff64bb5c          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/nJyIE57iTLez2J599Zg9hg/zh-cn_image_0000002815577936.png)          | #ff5be854          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/Kh5_7IvxRkKQ4QJSItvdqg/zh-cn_image_0000002843857679.png)        
        
          | theme.colors.fontPrimary          | 一级文本          | #e5000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/wz1noBTsQwyltDGmg0fOtw/zh-cn_image_0000002843777697.png)          | #e5ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/_QMVgqk0QNqziFhv7GrovA/zh-cn_image_0000002815737908.png)        
        
          | theme.colors.fontSecondary          | 二级文本          | #99000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/7Ff3BuqwQYOMXFTQN51tNg/zh-cn_image_0000002815577938.png)          | #99ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/Ei6SxKnQSlaYPLx5vNSJ7g/zh-cn_image_0000002843857681.png)        
        
          | theme.colors.fontTertiary          | 三级文本          | #66000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/cg_F1mgGTomLkjC3CeIe1g/zh-cn_image_0000002843777699.png)          | #66ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/don9hV8eRm2MJfCrowQIvQ/zh-cn_image_0000002815737910.png)        
        
          | theme.colors.fontFourth          | 四级文本          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/24RT-fgFS9GxKZqN4woK1w/zh-cn_image_0000002815577940.png)          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/j3loov9DSBCImk2XhBq4AA/zh-cn_image_0000002843857683.png)        
        
          | theme.colors.fontEmphasize          | 高亮文本          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/y7TMQ2KwQpS1VAa4SqFvBw/zh-cn_image_0000002843777693.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/D_zyuO4SQXix5yo3gQsUbg/zh-cn_image_0000002815737904.png)        
        
          | theme.colors.fontOnPrimary          | 一级文本反色          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/FER7th2jTKqprCE2uRAHaA/zh-cn_image_0000002843777701.png)          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/ol1T8iVkRD2G3zWSZGzawQ/zh-cn_image_0000002815737912.png)        
        
          | theme.colors.fontOnSecondary          | 二级文本反色          | #99ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/RKrhCUZpRLmJotFZg1a0aQ/zh-cn_image_0000002843857681.png)          | #99000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/Rz8lYr37T-CFOgp31S5lyQ/zh-cn_image_0000002815577938.png)        
        
          | theme.colors.fontOnTertiary          | 三级文本反色          | #66ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/A48hX_EIRwCu5Xo_jnamRg/zh-cn_image_0000002815737910.png)          | #66000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/0vucZ55mTtOXAAcJ3hdzqw/zh-cn_image_0000002843777699.png)        
        
          | theme.colors.fontOnFourth          | 四级文本反色          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/pWVvnczDSdSpP2lhTstygA/zh-cn_image_0000002843857683.png)          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/ngXk82TYQa6gQpddMauYEw/zh-cn_image_0000002815577940.png)        
        
          | theme.colors.iconPrimary          | 一级图标          | #e5000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/fWd7uftKQweSnNCxYKn3Yw/zh-cn_image_0000002843777697.png)          | #e5ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/KOxdsfsmTm-7qF-fSmx7GQ/zh-cn_image_0000002815737908.png)        
        
          | theme.colors.iconSecondary          | 二级图标          | #99000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/0x7yDNkRTqmDyxTt14ho0A/zh-cn_image_0000002815577938.png)          | #99ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/9AI7QId_Sua1ozIe2k8qXg/zh-cn_image_0000002843857681.png)        
        
          | theme.colors.iconTertiary          | 三级图标          | #66000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/gMMHtHQFS8iG62YGe7AUoA/zh-cn_image_0000002843777699.png)          | #66ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/x71hgscwRkSmygdJj54PYg/zh-cn_image_0000002815737910.png)        
        
          | theme.colors.iconFourth          | 四级图标          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/26QsR6nQSziCA6oiv1M4UA/zh-cn_image_0000002815577940.png)          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/m4JmoqOuR3m-6GMJ0x2c_w/zh-cn_image_0000002843857683.png)        
        
          | theme.colors.iconEmphasize          | 高亮图标          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/VWCj0gzQScyVDtzD0o8Htg/zh-cn_image_0000002843777693.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/hncqk-30QG2SZTq49uTgXg/zh-cn_image_0000002815737904.png)        
        
          | theme.colors.iconSubEmphasize          | 高亮辅助图标          | #660a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/-SyXg-trROOhSmiMcaOesw/zh-cn_image_0000002815577942.png)          | #66317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/RaZ8Ej1GTyeUo7PkU1CtZQ/zh-cn_image_0000002843857685.png)        
        
          | theme.colors.iconOnPrimary          | 一级图标反色          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/IWv8hbGlRYiVkrT4tNs6Lg/zh-cn_image_0000002843777701.png)          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/dZn1T9cnSBGFmKI50642qA/zh-cn_image_0000002815737912.png)        
        
          | theme.colors.iconOnSecondary          | 二级图标反色          | #99ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/tJDllPNJSRC5cuy0PF5uZA/zh-cn_image_0000002843857681.png)          | #99000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/UqOiVKRRQ7mFCSSIqX8KhA/zh-cn_image_0000002815577938.png)        
        
          | theme.colors.iconOnTertiary          | 三级图标反色          | #66ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/OEpX2e7eS_ebTxf4kg-l-A/zh-cn_image_0000002815737910.png)          | #66000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/w06jlKMVSG-1iJkzVgfjcw/zh-cn_image_0000002843777699.png)        
        
          | theme.colors.iconOnFourth          | 四级图标反色          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/-haxy4c-QPK2rX6g5x6nLQ/zh-cn_image_0000002843857683.png)          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/J9oQZaCHSIespiXt9uQpVw/zh-cn_image_0000002815577940.png)        
        
          | theme.colors.backgroundPrimary          | 一级背景（实色/不透明色）          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/gLm_ORMJQP2elwHFItCAbw/zh-cn_image_0000002843777701.png)          | #ffe5e5e5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/QhxgyMWjRY6MIG2GotUMZA/zh-cn_image_0000002843777703.png)        
        
          | theme.colors.backgroundSecondary          | 二级背景（实色/不透明色）          | #fff1f3f5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/xMGzU3v4SLinatl4RCMP8A/zh-cn_image_0000002815737914.png)          | #ff191a1c          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/2nPaj8IjRS6ZDNJkPCC3bA/zh-cn_image_0000002815577944.png)        
        
          | theme.colors.backgroundTertiary          | 三级背景（实色/不透明色）          | #ffe5e5ea          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/-t7Hp0HOT5SVopcjr7l3Gw/zh-cn_image_0000002843857687.png)          | #ff202224          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/fbTrR125Ri6TdAy9E04aag/zh-cn_image_0000002843777705.png)        
        
          | theme.colors.backgroundFourth          | 四级背景（实色/不透明色）          | #ffd1d1d6          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/66GDzE0XQTKQLPvcBIHQZg/zh-cn_image_0000002815737916.png)          | #ff2e3033          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/UVdU6-LMQEKiDhHXHp4mqA/zh-cn_image_0000002815577946.png)        
        
          | theme.colors.backgroundEmphasize          | 高亮背景（实色/不透明色）          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/6C0YtDpJSA6-vKQsbh79Nw/zh-cn_image_0000002843777693.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/jeJbS3ngS-agIDjdLlif0g/zh-cn_image_0000002815737904.png)        
        
          | theme.colors.compForegroundPrimary          | 前背景          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/JY2axReQQfaIiuSdR1yj6g/zh-cn_image_0000002815737912.png)          | #ffe5e5e5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/MyDMXBfuQm2luxUJaL2nzQ/zh-cn_image_0000002843777703.png)        
        
          | theme.colors.compBackgroundPrimary          | 白色背景          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/M087djWAQdeqWF3q27Kb7Q/zh-cn_image_0000002843777701.png)          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/NSG--yIuTiiu6SEO4M63nw/zh-cn_image_0000002843777701.png)        
        
          | theme.colors.compBackgroundPrimaryTran          | 白色透明背景          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/Xhj2u_CSSKa7BpQAUM6ivQ/zh-cn_image_0000002843777701.png)          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/PHLla-dZTgCW2_brsMkwtA/zh-cn_image_0000002843857683.png)        
        
          | theme.colors.compBackgroundPrimaryContrary          | 常亮背景          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/espmNJrgQxGcbApvVbc6WA/zh-cn_image_0000002843777701.png)          | #ffe5e5e5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/br3YHax_RGu6-foCOsE7cg/zh-cn_image_0000002843777703.png)        
        
          | theme.colors.compBackgroundGray          | 灰色背景          | #fff1f3f5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/j0UJrHKMRReaQIgF2MuPbQ/zh-cn_image_0000002815737914.png)          | #ffe5e5ea          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/DqTBXI7QQSKofX-d3Nv9pw/zh-cn_image_0000002843857687.png)        
        
          | theme.colors.compBackgroundSecondary          | 二级背景          | #19000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/zuyt9vOjS3inoLjNDZ4XSg/zh-cn_image_0000002843857689.png)          | #19ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/1LXKtYriR4yLwNnHzqgc2Q/zh-cn_image_0000002843777707.png)        
        
          | theme.colors.compBackgroundTertiary          | 三级背景          | #0c000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/1yGzL36AR0CMSqRnpAtUVw/zh-cn_image_0000002815737918.png)          | #0cffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/NBftriokSn-AggICNHuRjg/zh-cn_image_0000002815577948.png)        
        
          | theme.colors.compBackgroundEmphasize          | 高亮背景          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/uNBdYf31RNCRil3qDvh7dQ/zh-cn_image_0000002843777693.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/b8zbHimgS7ODVtMax_h1rA/zh-cn_image_0000002815737904.png)        
        
          | theme.colors.compBackgroundNeutral          | 黑色中性高亮背景          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/YB-_ie_pQJqRyRekriNybA/zh-cn_image_0000002815737912.png)          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/8b1domJ0Q3uPttYjTDQyVA/zh-cn_image_0000002843777701.png)        
        
          | theme.colors.compEmphasizeSecondary          | 20%高亮背景          | #330a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/aCJzUqZcSGW2W9xkxkAiWg/zh-cn_image_0000002843857691.png)          | #33317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/lknAZxXRR0qk0oOcDsyz0Q/zh-cn_image_0000002843777709.png)        
        
          | theme.colors.compEmphasizeTertiary          | 10%高亮背景          | #190a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/W3dvvR-jQla41SBJeuiP1Q/zh-cn_image_0000002815737920.png)          | #19317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/CXIqXgDKQVmMqaAYyK5L1Q/zh-cn_image_0000002815577950.png)        
        
          | theme.colors.compDivider          | 分割线颜色          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/0uEW9qvKS4KeVDKWJYP8cA/zh-cn_image_0000002815577940.png)          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/QbZMe5DCS-y5p79lCI7b2Q/zh-cn_image_0000002843857683.png)        
        
          | theme.colors.compCommonContrary          | 通用反色          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/K2P9wqebRaib6PaAxGrwLQ/zh-cn_image_0000002843777701.png)          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/UmK_eA0yQLGQDsFrYM0nVw/zh-cn_image_0000002815737912.png)        
        
          | theme.colors.compBackgroundFocus          | 获焦态背景色          | #fff1f3f5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/7bhhI2q2Que7LNKF98-vXw/zh-cn_image_0000002815737914.png)          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/OwKUKi3uTtiolUx6g9q1rQ/zh-cn_image_0000002815737912.png)        
        
          | theme.colors.compFocusedPrimary          | 获焦态一级反色          | #e5000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/MDTBnZZiS3a_DSbUJqVffw/zh-cn_image_0000002843777697.png)          | #e5ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/gvu-cW4DQ2O2xu2edn3VDg/zh-cn_image_0000002815737908.png)        
        
          | theme.colors.compFocusedSecondary          | 获焦态二级反色          | #99000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/M38m3SqtSVil89fpaGf4Vg/zh-cn_image_0000002815577938.png)          | #99ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/BTC1g4QzThGEai0m7xSHJA/zh-cn_image_0000002843857681.png)        
        
          | theme.colors.compFocusedTertiary          | 获焦态三级反色          | #66000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/2xcudZeQQs2lVbZqGEQ_8Q/zh-cn_image_0000002843777699.png)          | #66ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/7FHV76GLQQ2h00nqdQAX8g/zh-cn_image_0000002815737910.png)        
        
          | theme.colors.interactiveHover          | 通用悬停交互式颜色          | #0c000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/DXhWFCKqRTqLc_1Mne-IxA/zh-cn_image_0000002815737918.png)          | #0cffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/5l5-VMfqRwmtP76lfLKbKQ/zh-cn_image_0000002815577948.png)        
        
          | theme.colors.interactivePressed          | 通用按压交互式颜色          | #19000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/HjEavK_WQXOlEhGafHuP1w/zh-cn_image_0000002843857689.png)          | #19ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/FlMenyTOSZeWldi-mVBYMw/zh-cn_image_0000002843777707.png)        
        
          | theme.colors.interactiveFocus          | 通用获焦交互式颜色          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/iPt-LREqQOWuQU3GHGygDA/zh-cn_image_0000002843777693.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/88kdEMkCRsu0-2QHEg4Trg/zh-cn_image_0000002815737904.png)        
        
          | theme.colors.interactiveActive          | 通用激活交互式颜色          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/9BbZlL7zTtyT-6SQ9yXXWA/zh-cn_image_0000002843777693.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/a1h21QUmTVqmwvkb79KBYg/zh-cn_image_0000002815737904.png)        
        
          | theme.colors.interactiveSelect          | 通用选择交互式颜色          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/ceXDpkyuS0iWu7Y9cgsFeQ/zh-cn_image_0000002815577940.png)          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/BAOdd3vaQheCicb5eVv3rg/zh-cn_image_0000002843857683.png)        
        
          | theme.colors.interactiveClick          | 通用点击交互式颜色          | #19000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/WVxuAs54R4-l-cj2BL4Fww/zh-cn_image_0000002843857689.png)          | #19ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/24nyLeL4QnCRGMlGzaY-Ww/zh-cn_image_0000002843777707.png)        
             
     
     
各个token色值可影响的组件可参考[Colors](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-theme#colors)接口说明。
