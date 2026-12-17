[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commonevent-definitions)

[]()[]()  
# 系统公共事件定义
 

本文档提供系统所定义的公共事件类型的索引。
 
公共事件类型定义在[ohos.commonEvent模块的Support枚举](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-commonevent#support)中。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/Sn9GZsZiTp22EgXQyBLtQA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[系统定义的公共事件](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions)替代。
  

 
系统能力： SystemCapability.Notification.CommonEvent
 

- 
COMMON_EVENT_BOOT_COMPLETED(deprecated) 提示用户已完成引导并加载系统。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/PSmPrpsNTam6k63EiCVG7w/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用COMMON_EVENT_BOOT_COMPLETED替代。
  

  

- 值：usual.event.BOOT_COMPLETED

- 订阅者所需权限：ohos.permission.RECEIVER_STARTUP_COMPLETED（该权限仅系统应用可申请）

  

- 
COMMON_EVENT_LOCKED_BOOT_COMPLETED(deprecated) （预留事件，暂未支持）提示用户已完成引导，系统已加载，但屏幕仍锁定。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/IzVXrP4fRgmgfYdGykKUng/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_LOCKED_BOOT_COMPLETED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_locked_boot_completed)替代。
  

  

- 值：usual.event.LOCKED_BOOT_COMPLETED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_SHUTDOWN(deprecated) 提示设备正在关闭并将继续直至最终关闭。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/B5nIhaqWT3qxeDdmNkFqUQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_SHUTDOWN](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_shutdown)替代。
  

  

- 值：usual.event.SHUTDOWN

- 订阅者所需权限：无

  

- 
COMMON_EVENT_BATTERY_CHANGED(deprecated) 提示电池充电状态、电量和其他信息发生变化。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/SfC9bK8iTrehUadCsin27g/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BATTERY_CHANGED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_battery_changed)替代。
  

  

- 值：usual.event.BATTERY_CHANGED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_BATTERY_LOW(deprecated) 提示电池电量低。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/kppMVDrbRa2Lh09LC4Qn6w/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BATTERY_LOW](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_battery_low)替代。
  

  

- 值：usual.event.BATTERY_LOW

- 订阅者所需权限：无

  

- 
COMMON_EVENT_BATTERY_OKAY(deprecated) 提示电池退出低电量状态。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/qw0qjNxkSDOVigcfZNToPQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BATTERY_OKAY](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_battery_okay)替代。
  

  

- 值：usual.event.BATTERY_OKAY

- 订阅者所需权限：无

  

- 
COMMON_EVENT_POWER_CONNECTED(deprecated) 提示设备连接到外部电源。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/6cdROMU3SUGanyEmaUWUcg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_POWER_CONNECTED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_power_connected)替代。
  

  

- 值：usual.event.POWER_CONNECTED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_POWER_DISCONNECTED(deprecated) 提示设备与外部电源断开。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/lsYWuBuHTRy-i9w1_QMo4A/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_POWER_DISCONNECTED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_power_disconnected)替代。
  

  

- 值：usual.event.POWER_DISCONNECTED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_SCREEN_OFF(deprecated) 提示设备屏幕关闭且设备处于睡眠状态。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/aT3JfnLJR5eTHn-4l-E0hA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_SCREEN_OFF](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_screen_off)替代。
  

  

- 值：usual.event.SCREEN_OFF

- 订阅者所需权限：无

  

- 
COMMON_EVENT_SCREEN_ON(deprecated) 提示设备屏幕打开且设备处于交互状态。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/P0YxfZ8rRZqSA4Js9Ty77Q/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_SCREEN_ON](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_screen_on)替代。
  

  

- 值：usual.event.SCREEN_ON

- 订阅者所需权限：无

  

- 
COMMON_EVENT_THERMAL_LEVEL_CHANGED(deprecated) 提示设备热状态（温度等级）发生变化。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/hlekd9uoTiSHY_bbkiaaIw/note_3.0-zh-cn.png) 
 
从API version 8开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_THERMAL_LEVEL_CHANGED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_thermal_level_changed)替代。
  

  

- 值：usual.event.THERMAL_LEVEL_CHANGED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_USER_PRESENT(deprecated) （预留事件，暂未支持）提示用户解锁了设备。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/abImo9GMSOiGbnIQMAoZXA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_USER_PRESENT](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_user_presentdeprecated)替代。
  

  

- 值：usual.event.USER_PRESENT

- 订阅者所需权限：无

  

- 
COMMON_EVENT_TIME_TICK(deprecated) 提示系统时间发生更改（指时间正常流逝）。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/OQvyeWtTQta2UuZZW5blog/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_TIME_TICK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_time_tick)替代。
  

  

- 值：usual.event.TIME_TICK

- 订阅者所需权限：无

  

- 
COMMON_EVENT_TIME_CHANGED(deprecated) 提示系统时间被重新设置。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/lZUhLIGQTwaOFo9ITAZZ0w/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_TIME_CHANGED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_time_changed)替代。
  

  

- 值：usual.event.TIME_CHANGED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_DATE_CHANGED(deprecated) （预留事件，暂未支持）提示系统日期已更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/cYk363OYTdmtVXK_cIqHGg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_DATE_CHANGED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_date_changed)替代。
  

  

- 值：usual.event.DATE_CHANGED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_TIMEZONE_CHANGED(deprecated) 提示系统时区发生变更。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/A6-l5LYeT0267kE1fuQvbg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_TIMEZONE_CHANGED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_timezone_changed)替代。
  

  

- 值：usual.event.TIMEZONE_CHANGED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_CLOSE_SYSTEM_DIALOGS(deprecated) （预留事件，暂未支持）提示用户关闭临时系统对话框。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/2QYUXpcxQ3y93fVr9CQc6A/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_CLOSE_SYSTEM_DIALOGS](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_close_system_dialogs)替代。
  

  

- 值：usual.event.CLOSE_SYSTEM_DIALOGS

- 订阅者所需权限：无

  

- 
COMMON_EVENT_PACKAGE_ADDED(deprecated) 提示设备上已安装新应用程序包。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/vMZq9cwZR72gv-LQUxBk2g/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_PACKAGE_ADDED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_package_added)替代。
  

  

- 值：usual.event.PACKAGE_ADDED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_PACKAGE_REPLACED(deprecated) （预留事件，暂未支持）提示设备上已安装的旧版本应用程序已被新版本所替换。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/OduiULJpSN6Ck9IrqavhLg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_PACKAGE_REPLACED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_package_replaced)替代。
  

  

- 值：usual.event.PACKAGE_REPLACED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_MY_PACKAGE_REPLACED(deprecated) （预留事件，暂未支持）提示应用程序包的新版本已取代前一个版本。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/tyA9KWAIQ4ek5CAS-XYJOQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_MY_PACKAGE_REPLACED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_my_package_replaced)替代。
  

  

- 值：usual.event.MY_PACKAGE_REPLACED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_PACKAGE_REMOVED(deprecated) 提示已安装的应用程序已从设备卸载，但应用程序数据得到保留。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/hmIEHtlRQei88fB5Svum6g/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_PACKAGE_REMOVED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_package_removed)替代。
  

  

- 值：usual.event.PACKAGE_REMOVED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_BUNDLE_REMOVED(deprecated) （预留事件，暂未支持）提示已从设备中卸载已安装应用程序的附加包，但应用程序数据得到保留。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/TdDgpYq5RgqZYgoWvwkQ1w/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BUNDLE_REMOVED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bundle_removed)替代。
  

  

- 值：usual.event.BUNDLE_REMOVED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_PACKAGE_FULLY_REMOVED(deprecated) （预留事件，暂未支持）提示已从设备中完全卸载已安装的应用程序（包括应用程序数据和代码）。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/USq77wRFQGqxbJkX9NEETw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_PACKAGE_FULLY_REMOVED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_package_fully_removed)替代。
  

  

- 值：usual.event.PACKAGE_FULLY_REMOVED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_PACKAGE_CHANGED(deprecated) 提示应用程序包已发生更改（例如，包中的组件已启用或禁用）。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/rVWPi4cMRpC2PR0HzCNBGw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_PACKAGE_CHANGED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_package_changed)替代。
  

  

- 值：usual.event.PACKAGE_CHANGED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_PACKAGE_RESTARTED(deprecated) 提示用户终止了应用程序的所有进程并重启应用程序。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/0Y_Fc4H-Rc6P5iCV20db8w/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_PACKAGE_RESTARTED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_package_restarted)替代。
  

  

- 值：usual.event.PACKAGE_RESTARTED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_PACKAGE_DATA_CLEARED(deprecated) 提示用户清除了应用包数据。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/ZjO6EGXHTsmR6MNS7oXJiA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_PACKAGE_DATA_CLEARED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_package_data_cleared)替代。
  

  

- 值：usual.event.PACKAGE_DATA_CLEARED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_PACKAGES_SUSPENDED(deprecated) （预留事件，暂未支持）提示应用程序已挂起。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/jUCrZjtpQ4a72GHkAIIXJA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_PACKAGES_SUSPENDED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_packages_suspended)替代。
  

  

- 值：usual.event.PACKAGES_SUSPENDED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_PACKAGES_UNSUSPENDED(deprecated) （预留事件，暂未支持）提示应用HAP包未挂起（从挂起状态恢复）。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/YHQmuXsaS_-RhksQYI8QJA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_PACKAGES_UNSUSPENDED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_packages_unsuspended)替代。
  

  

- 值：usual.event.PACKAGES_UNSUSPENDED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_MY_PACKAGE_SUSPENDED(deprecated) 提示应用HAP包被挂起。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/kE8olYbTTsmJNLS_1IPtOw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_MY_PACKAGE_SUSPENDED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_my_package_suspended)替代。
  

  

- 值：usual.event.MY_PACKAGE_SUSPENDED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_MY_PACKAGE_UNSUSPENDED(deprecated) 提示应用包未挂起。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/w7i45zlaT8O_K2sforWU3A/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_MY_PACKAGE_UNSUSPENDED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_my_package_unsuspended)替代。
  

  

- 值：usual.event.MY_PACKAGE_UNSUSPENDED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_UID_REMOVED(deprecated) （预留事件，暂未支持）提示用户ID已从系统中删除。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/9ggLxU5VRxqk9t0nUxf8gQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_UID_REMOVED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_uid_removed)替代。
  

  

- 值：usual.event.UID_REMOVED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_PACKAGE_FIRST_LAUNCH(deprecated) （预留事件，暂未支持）提示首次启动已安装的应用程序。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/P51z0tLYR0WGwXFgZavpRQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_PACKAGE_FIRST_LAUNCH](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_package_first_launch)替代。
  

  

- 值：usual.event.PACKAGE_FIRST_LAUNCH

- 订阅者所需权限：无

  

- 
COMMON_EVENT_PACKAGE_NEEDS_VERIFICATION(deprecated) （预留事件，暂未支持）提示应用需要系统校验。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/HknoTxAVTJivWlIwlE6u3Q/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_PACKAGE_NEEDS_VERIFICATION](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_package_needs_verification)替代。
  

  

- 值：usual.event.PACKAGE_NEEDS_VERIFICATION

- 订阅者所需权限：无

  

- 
COMMON_EVENT_PACKAGE_VERIFIED(deprecated) （预留事件，暂未支持）提示应用已被系统校验。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/lDOHcBfbTqy7rqBSitDWdg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_PACKAGE_VERIFIED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_package_verified)替代。
  

  

- 值：usual.event.PACKAGE_VERIFIED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_EXTERNAL_APPLICATIONS_AVAILABLE(deprecated) （预留事件，暂未支持）提示安装在外部存储上的应用程序对系统可用。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/90T2pNCXSp-52u7j_OsSSA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_EXTERNAL_APPLICATIONS_AVAILABLE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_external_applications_available)替代。
  

  

- 值：usual.event.EXTERNAL_APPLICATIONS_AVAILABLE

- 订阅者所需权限：无

  

- 
COMMON_EVENT_EXTERNAL_APPLICATIONS_UNAVAILABLE(deprecated) （预留事件，暂未支持）提示安装在外部存储上的应用程序对系统不可用。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/WcKl_IGDQOyBuggpzBjQfQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_EXTERNAL_APPLICATIONS_UNAVAILABLE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_external_applications_unavailable)替代。
  

  

- 值：usual.event.EXTERNAL_APPLICATIONS_UNAVAILABLE

- 订阅者所需权限：无

  

- 
COMMON_EVENT_CONFIGURATION_CHANGED(deprecated) （预留事件，暂未支持）提示设备状态（例如，方向、区域设置等）已更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/LRXU_TSDS82ZIdsNuOoIEg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_CONFIGURATION_CHANGED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_configuration_changed)替代。
  

  

- 值：usual.event.CONFIGURATION_CHANGED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_LOCALE_CHANGED(deprecated) （预留事件，暂未支持）提示设备区域设置已更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/yzGpMpY7R3CtFbYzSwX3tw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_LOCALE_CHANGED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_locale_changed)替代。
  

  

- 值：usual.event.LOCALE_CHANGED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_MANAGE_PACKAGE_STORAGE(deprecated) （预留事件，暂未支持）提示设备存储空间不足。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/yc2WONqDT4OfIYxTAbuFdQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_MANAGE_PACKAGE_STORAGE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_manage_package_storage)替代。
  

  

- 值：usual.event.MANAGE_PACKAGE_STORAGE

- 订阅者所需权限：无

  

- 
COMMON_EVENT_DRIVE_MODE(deprecated) （预留事件，暂未支持）提示系统处于驾驶模式。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/fxjlrst6Raysl2O5XHcZNA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_DRIVE_MODE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_drive_mode)替代。
  

  

- 值：common.event.DRIVE_MODE

- 订阅者所需权限：无

  

- 
COMMON_EVENT_HOME_MODE(deprecated) （预留事件，暂未支持）提示系统处于HOME模式。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/Z0I73syYSK61ng4Uw7ie8A/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_HOME_MODE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_home_mode)替代。
  

  

- 值：common.event.HOME_MODE

- 订阅者所需权限：无

  

- 
COMMON_EVENT_OFFICE_MODE(deprecated) （预留事件，暂未支持）提示系统处于办公模式。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/l5UtwvpTRZqrN0BfOKumdw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_OFFICE_MODE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_office_mode)替代。
  

  

- 值：common.event.OFFICE_MODE

- 订阅者所需权限：无

  

- 
COMMON_EVENT_USER_STARTED(deprecated) （预留事件，暂未支持）提示用户已启动。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/Fj2raadSQfOZF6ANT21YwA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_USER_STARTED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_user_started)替代。
  

  

- 值：usual.event.USER_STARTED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_USER_BACKGROUND(deprecated) （预留事件，暂未支持）提示用户已被带到后台。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/XYWd1_RnQvuQCljScIukgA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_USER_BACKGROUND](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_user_background)替代。
  

  

- 值：usual.event.USER_BACKGROUND

- 订阅者所需权限：无

  

- 
COMMON_EVENT_USER_FOREGROUND(deprecated) （预留事件，暂未支持）提示用户已被带到前台。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/6hdvX15hQ3Wguk3yI5ongw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_USER_FOREGROUND](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_user_foreground)替代。
  

  

- 值：usual.event.USER_FOREGROUND

- 订阅者所需权限：无

  

- 
COMMON_EVENT_USER_SWITCHED(deprecated) 提示用户正在切换。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/pJzbbDXBRcStfrPeMOJ1Cg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用COMMON_EVENT_USER_SWITCHED替代。
  

  

- 值：usual.event.USER_SWITCHED

- 订阅者所需权限：ohos.permission.MANAGE_LOCAL_ACCOUNTS，该权限仅系统应用可申请。

  

- 
COMMON_EVENT_USER_STARTING(deprecated) （预留事件，暂未支持）提示用户正在启动。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/wHAdT4ckRvGY-u_U1lWKeQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_USER_STARTING](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_user_starting)替代。
  

  

- 值：usual.event.USER_STARTING

- 订阅者所需权限：ohos.permission.INTERACT_ACROSS_LOCAL_ACCOUNTS，该权限仅系统应用可申请。

  

- 
COMMON_EVENT_USER_UNLOCKED(deprecated) （预留事件，暂未支持）在重启后解锁时，提示当前用户的凭据加密存储已解锁。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/hYmC7zSiSsW36f8-eovvUg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_USER_UNLOCKED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_user_unlocked)替代。
  

  

- 值：usual.event.USER_UNLOCKED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_USER_STOPPING(deprecated) （预留事件，暂未支持）提示要停止用户。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/nbJuMSWBRG-_KRN6kXzExg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_USER_STOPPING](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_user_stopping)替代。
  

  

- 值：usual.event.USER_STOPPING

- 订阅者所需权限：ohos.permission.INTERACT_ACROSS_LOCAL_ACCOUNTS，该权限仅系统应用可申请。

  

- 
COMMON_EVENT_USER_STOPPED(deprecated) （预留事件，暂未支持）提示用户已停止。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/PHVGdjZvSgSGtoFN9o4VUw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_USER_STOPPED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_user_stopped)替代。
  

  

- 值：usual.event.USER_STOPPED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_WIFI_POWER_STATE(deprecated) 提示Wi-Fi功能状态的变更，如启用或禁用。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/V_IlQ40mTXmYKh3gV3-nmg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_WIFI_POWER_STATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_wifi_power_state)替代。
  

  

- 值：usual.event.wifi.POWER_STATE

- 订阅者所需权限：无

  

- 
COMMON_EVENT_WIFI_SCAN_FINISHED(deprecated) 提示Wi-Fi接入点已被扫描并证明可用。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/8WlzUnM0Q7Cgjrr2KLygLg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_WIFI_SCAN_FINISHED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_wifi_scan_finished)替代。
  

  

- 值：usual.event.wifi.SCAN_FINISHED

- 订阅者所需权限：ohos.permission.LOCATION

  

- 
COMMON_EVENT_WIFI_RSSI_VALUE(deprecated) 提示Wi-Fi信号强度（RSSI）改变。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/gu69WUCTRY-bzxFiy0sk_g/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_WIFI_RSSI_VALUE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_wifi_rssi_value)替代。
  

  

- 值：usual.event.wifi.RSSI_VALUE

- 订阅者所需权限：ohos.permission.GET_WIFI_INFO

  

- 
COMMON_EVENT_WIFI_CONN_STATE(deprecated) 提示Wi-Fi连接状态发生改变。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/lgjGwN4DQG2P_YaPIKfDNw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_WIFI_CONN_STATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_wifi_conn_state)替代。
  

  

- 值：usual.event.wifi.CONN_STATE

- 订阅者所需权限：无

  

- 
COMMON_EVENT_WIFI_HOTSPOT_STATE(deprecated) 提示Wi-Fi热点功能状态的变更，如启用或禁用。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/dvxADbl-SZylv5RW_uotPw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_WIFI_HOTSPOT_STATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_wifi_hotspot_state)替代。
  

  

- 值：usual.event.wifi.HOTSPOT_STATE

- 订阅者所需权限：无

  

- 
COMMON_EVENT_WIFI_AP_STA_JOIN(deprecated) 提示有客户端加入当前设备Wi-Fi热点。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/TESbyshASdG3Ts3UZOu7yQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_WIFI_AP_STA_JOIN](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_wifi_ap_sta_join)替代。
  

  

- 值：usual.event.wifi.WIFI_HS_STA_JOIN

- 订阅者所需权限：ohos.permission.GET_WIFI_INFO

  

- 
COMMON_EVENT_WIFI_AP_STA_LEAVE(deprecated) 提示客户端已断开与当前设备Wi-Fi热点的连接。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/lSi6er0JSk6YWPp7T1N0Ww/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_WIFI_AP_STA_LEAVE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_wifi_ap_sta_leave)替代。
  

  

- 值：usual.event.wifi.WIFI_HS_STA_LEAVE

- 订阅者所需权限：ohos.permission.GET_WIFI_INFO

  

- 
COMMON_EVENT_WIFI_MPLINK_STATE_CHANGE(deprecated) 提示MPLink（增强Wi-Fi功能）状态已更改（暂不支持）。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/zRXFzoOPTCG2G3E9S12gbA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_WIFI_MPLINK_STATE_CHANGE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_wifi_mplink_state_change)替代。
  

  

- 值：usual.event.wifi.mplink.STATE_CHANGE

- 订阅者所需权限：无

  

- 
COMMON_EVENT_WIFI_P2P_CONN_STATE(deprecated) 提示Wi-Fi P2P连接状态改变。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/UPd-0B1pTcGKUEYRyaLGJA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_WIFI_P2P_CONN_STATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_wifi_p2p_conn_state)替代。
  

  

- 值：usual.event.wifi.p2p.CONN_STATE_CHANGE

- 订阅者所需权限：ohos.permission.GET_WIFI_INFO and ohos.permission.LOCATION

  

- 
COMMON_EVENT_WIFI_P2P_STATE_CHANGED(deprecated) 提示Wi-Fi P2P状态发生变更，如启用和禁用。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/T1j-3bqFQuW7SLi5-FNtwg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_WIFI_P2P_STATE_CHANGED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_wifi_p2p_state_changed)替代。
  

  

- 值：usual.event.wifi.p2p.STATE_CHANGE

- 订阅者所需权限：ohos.permission.GET_WIFI_INFO

  

- 
COMMON_EVENT_WIFI_P2P_PEERS_STATE_CHANGED(deprecated) 提示Wi-Fi P2P对等体状态变化。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/yh-7zdI2RpKrRAYp8MNyJQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_WIFI_P2P_PEERS_STATE_CHANGED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_wifi_p2p_peers_state_changed)替代。
  

  

- 值：usual.event.wifi.p2p.DEVICES_CHANGE

- 订阅者所需权限：ohos.permission.GET_WIFI_INFO

  

- 
COMMON_EVENT_WIFI_P2P_PEERS_DISCOVERY_STATE_CHANGED(deprecated) 提示Wi-Fi P2P发现状态变化。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/9S9z6YkoR26KZZje6dLm-A/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_WIFI_P2P_PEERS_DISCOVERY_STATE_CHANGED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_wifi_p2p_peers_discovery_state_changed)替代。
  

  

- 值：usual.event.wifi.p2p.PEER_DISCOVERY_STATE_CHANGE

- 订阅者所需权限：ohos.permission.GET_WIFI_INFO

  

- 
COMMON_EVENT_WIFI_P2P_CURRENT_DEVICE_STATE_CHANGED(deprecated) 提示Wi-Fi P2P当前设备状态变化。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/hQ5FgJNHTGSFZ5-RM4iJHw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_WIFI_P2P_CURRENT_DEVICE_STATE_CHANGED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_wifi_p2p_current_device_state_changed)替代。
  

  

- 值：usual.event.wifi.p2p.CURRENT_DEVICE_CHANGE

- 订阅者所需权限：ohos.permission.GET_WIFI_INFO

  

- 
COMMON_EVENT_WIFI_P2P_GROUP_STATE_CHANGED(deprecated) 提示Wi-Fi P2P群组信息已更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/ti6vXmLeQf6G6rt_QfZdTA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_WIFI_P2P_GROUP_STATE_CHANGED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_wifi_p2p_group_state_changed)替代。
  

  

- 值：usual.event.wifi.p2p.GROUP_STATE_CHANGED

- 订阅者所需权限：ohos.permission.GET_WIFI_INFO

  

- 
COMMON_EVENT_BLUETOOTH_HANDSFREE_AG_CONNECT_STATE_UPDATE(deprecated) （预留事件，暂未支持）提示蓝牙免提通信连接状态。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/5J_U47DKTzezyvEKTjLmKQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_HANDSFREE_AG_CONNECT_STATE_UPDATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_handsfree_ag_connect_state_updatedeprecated)替代。
  

  

- 值：usual.event.bluetooth.handsfree.ag.CONNECT_STATE_UPDATE

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_HANDSFREE_AG_CURRENT_DEVICE_UPDATE(deprecated) （预留事件，暂未支持）提示连接到具有蓝牙免提功能的设备处于活动状态。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/kFUDsOfdTR63a6r5s0ttyg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_HANDSFREE_AG_CURRENT_DEVICE_UPDATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_handsfree_ag_current_device_updatedeprecated)替代。
  

  

- 值：usual.event.bluetooth.handsfree.ag.CURRENT_DEVICE_UPDATE

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_HANDSFREE_AG_AUDIO_STATE_UPDATE(deprecated) （预留事件，暂未支持）提示蓝牙A2DP连接状态已更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/ZOfZ-GRRS_GmJl5_to0bfg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_HANDSFREE_AG_AUDIO_STATE_UPDATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_handsfree_ag_audio_state_updatedeprecated)替代。
  

  

- 值：usual.event.bluetooth.handsfree.ag.AUDIO_STATE_UPDATE

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_A2DPSOURCE_CONNECT_STATE_UPDATE(deprecated) （预留事件，暂未支持）提示蓝牙A2DP连接状态。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/ck2o5iMHR3qIJJqCTjq2kQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_A2DPSOURCE_CONNECT_STATE_UPDATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_a2dpsource_connect_state_updatedeprecated)替代。
  

  

- 值：usual.event.bluetooth.a2dpsource.CONNECT_STATE_UPDATE

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_A2DPSOURCE_CURRENT_DEVICE_UPDATE(deprecated) （预留事件，暂未支持）提示使用蓝牙A2DP连接的设备处于活动状态。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/LTWrtLEFTgmGACc635QTjw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_A2DPSOURCE_CURRENT_DEVICE_UPDATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_a2dpsource_current_device_updatedeprecated)替代。
  

  

- 值：usual.event.bluetooth.a2dpsource.CURRENT_DEVICE_UPDATE

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_A2DPSOURCE_PLAYING_STATE_UPDATE(deprecated) （预留事件，暂未支持）提示蓝牙A2DP播放状态发生改变。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/qgqHXEfqS0epCzOCvPzC5Q/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_A2DPSOURCE_PLAYING_STATE_UPDATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_a2dpsource_playing_state_updatedeprecated)替代。
  

  

- 值：usual.event.bluetooth.a2dpsource.PLAYING_STATE_UPDATE

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_A2DPSOURCE_AVRCP_CONNECT_STATE_UPDATE(deprecated) （预留事件，暂未支持）提示蓝牙A2DP的AVRCP连接状态已更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/8I2ZqsyhQ-q4233HuR20Hw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_A2DPSOURCE_AVRCP_CONNECT_STATE_UPDATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_a2dpsource_avrcp_connect_state_updatedeprecated)替代。
  

  

- 值：usual.event.bluetooth.a2dpsource.AVRCP_CONNECT_STATE_UPDATE

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_A2DPSOURCE_CODEC_VALUE_UPDATE(deprecated) （预留事件，暂未支持）提示蓝牙A2DP音频编解码状态更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/KcLhDekYThiAP4TlHF4Alw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_A2DPSOURCE_CODEC_VALUE_UPDATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_a2dpsource_codec_value_updatedeprecated)替代。
  

  

- 值：usual.event.bluetooth.a2dpsource.CODEC_VALUE_UPDATE

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_DISCOVERED(deprecated) （预留事件，暂未支持）提示发现远程蓝牙设备。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/oi3NylzWRDmi8DsItrLAjA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_DISCOVERED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_remotedevice_discovereddeprecated)替代。
  

  

- 值：usual.event.bluetooth.remotedevice.DISCOVERED

- 订阅者所需权限：ohos.permission.LOCATION and ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_CLASS_VALUE_UPDATE(deprecated) （预留事件，暂未支持）提示远程蓝牙设备的蓝牙类别已更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/tsqSIzgJQ4u9P7l7H8yX2Q/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_CLASS_VALUE_UPDATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_remotedevice_class_value_updatedeprecated)替代。
  

  

- 值：usual.event.bluetooth.remotedevice.CLASS_VALUE_UPDATE

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_ACL_CONNECTED(deprecated) （预留事件，暂未支持）提示已与远程蓝牙设备建立低级别（ACL）连接。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/BUzTjqfER_uE73af6LCz5g/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_ACL_CONNECTED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_remotedevice_acl_connecteddeprecated)替代。
  

  

- 值：usual.event.bluetooth.remotedevice.ACL_CONNECTED

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_ACL_DISCONNECTED(deprecated) （预留事件，暂未支持）提示低级别（ACL）连接已从远程蓝牙设备断开。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/Po0fTPn0RWWnNQlqOrAvbw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_ACL_DISCONNECTED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_remotedevice_acl_disconnecteddeprecated)替代。
  

  

- 值：usual.event.bluetooth.remotedevice.ACL_DISCONNECTED

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_NAME_UPDATE(deprecated) （预留事件，暂未支持）提示远程蓝牙设备的友好名称首次被检索或自上次检索以来被更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/jS7UeJoYSNyBtsXRveftkQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_NAME_UPDATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_remotedevice_name_updatedeprecated)替代。
  

  

- 值：usual.event.bluetooth.remotedevice.NAME_UPDATE

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_PAIR_STATE(deprecated) （预留事件，暂未支持）提示远程蓝牙设备连接状态更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/Wyb-UxCiSlGaE-DsnSN_yQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_PAIR_STATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_remotedevice_pair_statedeprecated)替代。
  

  

- 值：usual.event.bluetooth.remotedevice.PAIR_STATE

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_BATTERY_VALUE_UPDATE(deprecated) （预留事件，暂未支持）提示远程蓝牙设备的电池电量首次被检索或自上次检索以来被更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/SnPjnVZqR1iVi8_fvyqWEw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_BATTERY_VALUE_UPDATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_remotedevice_battery_value_updatedeprecated)替代。
  

  

- 值：usual.event.bluetooth.remotedevice.BATTERY_VALUE_UPDATE

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_SDP_RESULT(deprecated) （预留事件，暂未支持）提示远程蓝牙设备SDP状态。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/zek0mBvrSEOqTV2x4I63GQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_SDP_RESULT](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_remotedevice_sdp_resultdeprecated)替代。
  

  

- 值：usual.event.bluetooth.remotedevice.SDP_RESULT

- 订阅者所需权限：无

  

- 
COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_UUID_VALUE(deprecated) （预留事件，暂未支持）提示远程蓝牙设备UUID连接状态。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/GwxhTraJSe-LpH0zKYijoA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_UUID_VALUE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_remotedevice_uuid_valuedeprecated)替代。
  

  

- 值：usual.event.bluetooth.remotedevice.UUID_VALUE

- 订阅者所需权限：ohos.permission.DISCOVER_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_PAIRING_REQ(deprecated) （预留事件，暂未支持）提示远程蓝牙设备配对请求。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/nDE2CYM-QrusT-xq8kuNLA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_PAIRING_REQ](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_remotedevice_pairing_reqdeprecated)替代。
  

  

- 值：usual.event.bluetooth.remotedevice.PAIRING_REQ

- 订阅者所需权限：ohos.permission.DISCOVER_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_PAIRING_CANCEL(deprecated) （预留事件，暂未支持）提示取消蓝牙配对。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/Xt-2h_wLSsGsgNJdov57Rw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_PAIRING_CANCEL](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_remotedevice_pairing_canceldeprecated)替代。
  

  

- 值：usual.event.bluetooth.remotedevice.PAIRING_CANCEL

- 订阅者所需权限：无

  

- 
COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_CONNECT_REQ(deprecated) （预留事件，暂未支持）提示远程蓝牙设备连接请求。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/0lPAI7ZRTp28OVNrSWtBEw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_CONNECT_REQ](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_remotedevice_connect_reqdeprecated)替代。
  

  

- 值：usual.event.bluetooth.remotedevice.CONNECT_REQ

- 订阅者所需权限：无

  

- 
COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_CONNECT_REPLY(deprecated) （预留事件，暂未支持）提示远程蓝牙设备连接请求响应。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/tTkn-fa4TIGZmMKTxY9Xrw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_CONNECT_REPLY](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_remotedevice_connect_replydeprecated)替代。
  

  

- 值：usual.event.bluetooth.remotedevice.CONNECT_REPLY

- 订阅者所需权限：无

  

- 
COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_CONNECT_CANCEL(deprecated) （预留事件，暂未支持）提示取消与远程蓝牙设备的连接。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/xaCObUNaRFaVj4G2QjXS1Q/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_REMOTEDEVICE_CONNECT_CANCEL](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_remotedevice_connect_canceldeprecated)替代。
  

  

- 值：usual.event.bluetooth.remotedevice.CONNECT_CANCEL

- 订阅者所需权限：无

  

- 
COMMON_EVENT_BLUETOOTH_HANDSFREEUNIT_CONNECT_STATE_UPDATE(deprecated) （预留事件，暂未支持）提示蓝牙免提连接状态已更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/kbj7-Pg1TzO2MimJipMQRw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_HANDSFREEUNIT_CONNECT_STATE_UPDATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_handsfreeunit_connect_state_updatedeprecated)替代。
  

  

- 值：usual.event.bluetooth.handsfreeunit.CONNECT_STATE_UPDATE

- 订阅者所需权限：无

  

- 
COMMON_EVENT_BLUETOOTH_HANDSFREEUNIT_AUDIO_STATE_UPDATE(deprecated) （预留事件，暂未支持）提示蓝牙免提音频状态已更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/ZEe_uj7JRFSRKPkON1drMQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_HANDSFREEUNIT_AUDIO_STATE_UPDATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_handsfreeunit_audio_state_updatedeprecated)替代。
  

  

- 值：usual.event.bluetooth.handsfreeunit.AUDIO_STATE_UPDATE

- 订阅者所需权限：无

  

- 
COMMON_EVENT_BLUETOOTH_HANDSFREEUNIT_AG_COMMON_EVENT(deprecated) （预留事件，暂未支持）提示蓝牙免提音频网关状态已更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/zgjin4RFQRil-FHclr0MZg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_HANDSFREEUNIT_AG_COMMON_EVENT](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_handsfreeunit_ag_common_eventdeprecated)替代。
  

  

- 值：usual.event.bluetooth.handsfreeunit.AG_COMMON_EVENT

- 订阅者所需权限：无

  

- 
COMMON_EVENT_BLUETOOTH_HANDSFREEUNIT_AG_CALL_STATE_UPDATE(deprecated) （预留事件，暂未支持）提示蓝牙免提呼叫状态已更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/8WqBsOMBSL-tOFgOlqHf-A/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_HANDSFREEUNIT_AG_CALL_STATE_UPDATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_handsfreeunit_ag_call_state_updatedeprecated)替代。
  

  

- 值：usual.event.bluetooth.handsfreeunit.AG_CALL_STATE_UPDATE

- 订阅者所需权限：无

  

- 
COMMON_EVENT_BLUETOOTH_HOST_STATE_UPDATE(deprecated) （预留事件，暂未支持）提示蓝牙适配器状态已更改，例如蓝牙已打开或关闭。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/3d914ANvRoe7zvR257lxfg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_HOST_STATE_UPDATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_host_state_updatedeprecated)替代。
  

  

- 值：usual.event.bluetooth.host.STATE_UPDATE

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_HOST_REQ_DISCOVERABLE(deprecated) （预留事件，暂未支持）提示用户允许扫描蓝牙请求。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/cmKz3iZeS0eMcn8S0Vl7XQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_HOST_REQ_DISCOVERABLE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_host_req_discoverabledeprecated)替代。
  

  

- 值：usual.event.bluetooth.host.REQ_DISCOVERABLE

- 订阅者所需权限：无

  

- 
COMMON_EVENT_BLUETOOTH_HOST_REQ_ENABLE(deprecated) （预留事件，暂未支持）提示用户打开蓝牙请求。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/KY4VMC0wT6KHGbu8Uv-w5g/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_HOST_REQ_ENABLE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_host_req_enabledeprecated)替代。
  

  

- 值：usual.event.bluetooth.host.REQ_ENABLE

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_HOST_REQ_DISABLE(deprecated) （预留事件，暂未支持）提示用户关闭蓝牙请求。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/rjYI5uBUQAeBR7ybPM3uPA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_HOST_REQ_DISABLE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_host_req_disabledeprecated)替代。
  

  

- 值：usual.event.bluetooth.host.REQ_DISABLE

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_HOST_SCAN_MODE_UPDATE(deprecated) （预留事件，暂未支持）提示设备蓝牙扫描模式更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/aB5APF6MSOCbbY5uimRsRA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_HOST_SCAN_MODE_UPDATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_host_scan_mode_updatedeprecated)替代。
  

  

- 值：usual.event.bluetooth.host.SCAN_MODE_UPDATE

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_HOST_DISCOVERY_STARTED(deprecated) （预留事件，暂未支持）提示设备上已启动蓝牙扫描。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/rw5NJqTLRUyXVRnk9rCIQA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_HOST_DISCOVERY_STARTED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_host_discovery_starteddeprecated)替代。
  

  

- 值：usual.event.bluetooth.host.DISCOVERY_STARTED

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_HOST_DISCOVERY_FINISHED(deprecated) （预留事件，暂未支持）提示设备上蓝牙扫描完成。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/449KWeYmSoS11y2fnSaAhg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_HOST_DISCOVERY_FINISHED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_host_discovery_finisheddeprecated)替代。
  

  

- 值：usual.event.bluetooth.host.DISCOVERY_FINISHED

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_HOST_NAME_UPDATE(deprecated) （预留事件，暂未支持）提示设备蓝牙适配器名称已更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/QF7hEeswRtWKaqX1iqMpPg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_HOST_NAME_UPDATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_host_name_updatedeprecated)替代。
  

  

- 值：usual.event.bluetooth.host.NAME_UPDATE

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_A2DPSINK_CONNECT_STATE_UPDATE(deprecated) （预留事件，暂未支持）提示蓝牙A2DP宿的连接状态已更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/RQwcckmFQ8-zGrToJfxPHg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_A2DPSINK_CONNECT_STATE_UPDATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_a2dpsink_connect_state_updatedeprecated)替代。
  

  

- 值：usual.event.bluetooth.a2dpsink.CONNECT_STATE_UPDATE

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_A2DPSINK_PLAYING_STATE_UPDATE(deprecated) （预留事件，暂未支持）提示蓝牙A2DP宿的播放状态发生改变。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/C1OMzu_YTmaY-dOqY98-rw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_A2DPSINK_PLAYING_STATE_UPDATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_a2dpsink_playing_state_updatedeprecated)替代。
  

  

- 值：usual.event.bluetooth.a2dpsink.PLAYING_STATE_UPDATE

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_BLUETOOTH_A2DPSINK_AUDIO_STATE_UPDATE(deprecated) （预留事件，暂未支持）提示蓝牙A2DP宿的音频状态已更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/e9I-PWyUShKqdiOJY6-iNg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_BLUETOOTH_A2DPSINK_AUDIO_STATE_UPDATE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_bluetooth_a2dpsink_audio_state_updatedeprecated)替代。
  

  

- 值：usual.event.bluetooth.a2dpsink.AUDIO_STATE_UPDATE

- 订阅者所需权限：ohos.permission.USE_BLUETOOTH

  

- 
COMMON_EVENT_NFC_ACTION_ADAPTER_STATE_CHANGED(deprecated) （预留事件，暂未支持）提示设备NFC适配器状态已更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/hXDkwvxNTRmgPK-xBUTUwQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_NFC_ACTION_ADAPTER_STATE_CHANGED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_nfc_action_adapter_state_changed)替代。
  

  

- 值：usual.event.nfc.action.ADAPTER_STATE_CHANGED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_NFC_ACTION_RF_FIELD_ON_DETECTED(deprecated) （预留事件，暂未支持）提示检测到NFC设备RF字段处于使能状态。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/8IPLmqNKRGmUWy-dqCLH7w/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_NFC_ACTION_RF_FIELD_ON_DETECTED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_nfc_action_rf_field_on_detected)替代。
  

  

- 值：usual.event.nfc.action.RF_FIELD_ON_DETECTED

- 订阅者所需权限：ohos.permission.MANAGE_SECURE_SETTINGS（该权限仅系统应用可申请）

  

- 
COMMON_EVENT_NFC_ACTION_RF_FIELD_OFF_DETECTED(deprecated) （预留事件，暂未支持）提示检测到NFC设备RF字段处于关闭状态。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/JCNife5-THSdw_JnNUUNpg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_NFC_ACTION_RF_FIELD_OFF_DETECTED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_nfc_action_rf_field_off_detected)替代。
  

  

- 值：usual.event.nfc.action.RF_FIELD_OFF_DETECTED

- 订阅者所需权限：ohos.permission.MANAGE_SECURE_SETTINGS（该权限仅系统应用可申请）

  

- 
COMMON_EVENT_DISCHARGING(deprecated) 提示系统停止为电池充电。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/I1gTMFo4TsanmhPOVQP7hg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_DISCHARGING](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_discharging)替代。
  

  

- 值：usual.event.DISCHARGING

- 订阅者所需权限：无

  

- 
COMMON_EVENT_CHARGING(deprecated) 提示系统开始为电池充电。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/KT2An4Y2RAmkRkuyvv1NmA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_CHARGING](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_charging)替代。
  

  

- 值：usual.event.CHARGING

- 订阅者所需权限：无

  

- 
COMMON_EVENT_DEVICE_IDLE_MODE_CHANGED(deprecated) （预留事件，暂未支持）提示系统空闲模式已更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/Wb6mAEq-SnmZvz4qy1n4fw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_DEVICE_IDLE_MODE_CHANGED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_device_idle_mode_changed)替代。
  

  

- 值：usual.event.DEVICE_IDLE_MODE_CHANGED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_POWER_SAVE_MODE_CHANGED(deprecated) 提示系统节能模式更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/EDBrQE-gTISoaRuresfBTQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_POWER_SAVE_MODE_CHANGED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_power_save_mode_changed)替代。
  

  

- 值：usual.event.POWER_SAVE_MODE_CHANGED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_USER_ADDED(deprecated) 提示用户已添加到系统中。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/BIbMNWi4RR-cNrL-y795Bw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用COMMON_EVENT_USER_ADDED替代。
  

  

- 值：usual.event.USER_ADDED

- 订阅者所需权限：ohos.permission.MANAGE_LOCAL_ACCOUNTS，该权限仅系统应用可申请。

  

- 
COMMON_EVENT_USER_REMOVED(deprecated) 提示用户已从系统中删除。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/OyGhAmeFTjWPyBHU6eiLQA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用COMMON_EVENT_USER_REMOVED替代。
  

  

- 值：usual.event.USER_REMOVED

- 订阅者所需权限：ohos.permission.MANAGE_LOCAL_ACCOUNTS，该权限仅系统应用可申请。

  

- 
COMMON_EVENT_ABILITY_ADDED(deprecated) （预留事件，暂未支持）提示有某个能力已被添加。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/fvYluTtoQvqgBsvjB2euUg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_ABILITY_ADDED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_ability_added)替代。
  

  

- 值：usual.event.ABILITY_ADDED

- 订阅者所需权限：ohos.permission.LISTEN_BUNDLE_CHANGE

  

- 
COMMON_EVENT_ABILITY_REMOVED(deprecated) （预留事件，暂未支持）提示已删除某个能力。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/OTiWK5QnQ6qqSvYI5a4UTg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_ABILITY_REMOVED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_ability_removed)替代。
  

  

- 值：usual.event.ABILITY_REMOVED

- 订阅者所需权限：ohos.permission.LISTEN_BUNDLE_CHANGE

  

- 
COMMON_EVENT_ABILITY_UPDATED(deprecated) （预留事件，暂未支持）提示能力已更新。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/-zOp_brXSZSlYgEQPxgd2A/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_ABILITY_UPDATED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_ability_updated)替代。
  

  

- 值：usual.event.ABILITY_UPDATED

- 订阅者所需权限：ohos.permission.LISTEN_BUNDLE_CHANGE

  

- 
COMMON_EVENT_LOCATION_MODE_STATE_CHANGED(deprecated) （预留事件，暂未支持）提示系统定位模式已更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/SVpSnl56Sw2-ec1FQzsBaA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_LOCATION_MODE_STATE_CHANGED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_location_mode_state_changed)替代。
  

  

- 值：usual.event.location.MODE_STATE_CHANGED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_IVI_SLEEP(deprecated) （预留事件，暂未支持）提示车辆的车载信息娱乐（IVI）系统正在休眠。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/m9JOpP5lSze2UxUmkZR3qg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_IVI_SLEEP](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_ivi_sleep)替代。
  

  

- 值：common.event.IVI_SLEEP

- 订阅者所需权限：无

  

- 
COMMON_EVENT_IVI_PAUSE(deprecated) （预留事件，暂未支持）提示车辆的车载信息娱乐（IVI）系统已休眠，并通知应用程序停止播放。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/VPNaOYeGRK6f-jrtwu-ppA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_IVI_PAUSE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_ivi_pause)替代。
  

  

- 值：common.event.IVI_PAUSE

- 订阅者所需权限：无

  

- 
COMMON_EVENT_IVI_STANDBY(deprecated) （预留事件，暂未支持）提示车辆的车载信息娱乐（IVI）系统中的第三方应用暂停当前工作。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/7CRH11dATOmg1hZXbfp9iQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_IVI_STANDBY](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_ivi_standby)替代。
  

  

- 值：common.event.IVI_STANDBY

- 订阅者所需权限：无

  

- 
COMMON_EVENT_IVI_LASTMODE_SAVE(deprecated) （预留事件，暂未支持）提示车辆的车载信息娱乐（IVI）系统中的第三方应用保存其最后一个模式。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/truDYEf7S72ukuWssW1ktQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_IVI_LASTMODE_SAVE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_ivi_lastmode_save)替代。
  

  

- 值：common.event.IVI_LASTMODE_SAVE

- 订阅者所需权限：无

  

- 
COMMON_EVENT_IVI_VOLTAGE_ABNORMAL(deprecated) （预留事件，暂未支持）提示车辆电源系统电压异常。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/67MkWgHeRjyl-9-fBMOchA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_IVI_VOLTAGE_ABNORMAL](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_ivi_voltage_abnormal)替代。
  

  

- 值：common.event.IVI_VOLTAGE_ABNORMAL

- 订阅者所需权限：无

  

- 
COMMON_EVENT_IVI_HIGH_TEMPERATURE(deprecated) （预留事件，暂未支持）提示车辆的车载信息娱乐（IVI）系统温度过高。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/Tmg6uJ44R7CzZhfhGTBXxw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_IVI_HIGH_TEMPERATURE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_ivi_high_temperature)替代。
  

  

- 值：common.event.IVI_HIGH_TEMPERATURE

- 订阅者所需权限：无

  

- 
COMMON_EVENT_IVI_EXTREME_TEMPERATURE(deprecated) （预留事件，暂未支持）提示车辆的车载信息娱乐（IVI）系统温度极高。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/eAC7Z_70Ti-OgwwCDE6s0g/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_IVI_EXTREME_TEMPERATURE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_ivi_extreme_temperature)替代。
  

  

- 值：common.event.IVI_EXTREME_TEMPERATURE

- 订阅者所需权限：无

  

- 
COMMON_EVENT_IVI_TEMPERATURE_ABNORMAL(deprecated) （预留事件，暂未支持）提示车辆的车载信息娱乐（IVI）系统具有极端温度。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/9L7Jly_CRaq82sP8sgYO8w/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_IVI_TEMPERATURE_ABNORMAL](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_ivi_temperature_abnormal)替代。
  

  

- 值：common.event.IVI_TEMPERATURE_ABNORMAL

- 订阅者所需权限：无

  

- 
COMMON_EVENT_IVI_VOLTAGE_RECOVERY(deprecated) （预留事件，暂未支持）提示车辆电源系统电压恢复正常。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/8cn-GrLWR8i3dwE6Bn-jcw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_IVI_VOLTAGE_RECOVERY](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_ivi_voltage_recovery)替代。
  

  

- 值：common.event.IVI_VOLTAGE_RECOVERY

- 订阅者所需权限：无

  

- 
COMMON_EVENT_IVI_TEMPERATURE_RECOVERY(deprecated) （预留事件，暂未支持）提示车载系统温度恢复正常。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/90lu9xMKTTqNG72zUnLpYg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_IVI_TEMPERATURE_RECOVERY](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_ivi_temperature_recovery)替代。
  

  

- 值：common.event.IVI_TEMPERATURE_RECOVERY

- 订阅者所需权限：无

  

- 
COMMON_EVENT_IVI_ACTIVE(deprecated) （预留事件，暂未支持）提示车载系统电池服务处于活动状态。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/UkjYDsW4SHahBQRyoa-OPQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_IVI_ACTIVE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_ivi_active)替代。
  

  

- 值：common.event.IVI_ACTIVE

- 订阅者所需权限：无

  

- 
COMMON_EVENT_USB_DEVICE_ATTACHED(deprecated) 当用户设备作为USB主机时，提示USB设备已挂载。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/NBSV6WpuQWeUCc63LCepBA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_USB_DEVICE_ATTACHED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_usb_device_attached)替代。
  

  

- 值：usual.event.hardware.usb.action.USB_DEVICE_ATTACHED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_USB_DEVICE_DETACHED(deprecated) 当用户设备作为USB主机时，提示USB设备被卸载。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/od41F0qoTdyj6ejmep-brA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_USB_DEVICE_DETACHED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_usb_device_detached)替代。
  

  

- 值：usual.event.hardware.usb.action.USB_DEVICE_DETACHED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_USB_ACCESSORY_ATTACHED(deprecated) （预留事件，暂未支持）提示已连接USB附件。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/B8dnSsz4SuCTsmgUKrBbIg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_USB_ACCESSORY_ATTACHED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_usb_accessory_attached)替代。
  

  

- 值：usual.event.hardware.usb.action.USB_ACCESSORY_ATTACHED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_USB_ACCESSORY_DETACHED(deprecated) （预留事件，暂未支持）提示USB附件被卸载。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/UbiRGxLOSo2TAtZWKR6-nQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_USB_ACCESSORY_DETACHED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_usb_accessory_detached)替代。
  

  

- 值：usual.event.hardware.usb.action.USB_ACCESSORY_DETACHED

- 订阅者所需权限：无

  

- 
COMMON_EVENT_DISK_REMOVED(deprecated) （预留事件，暂未支持）提示外部存储设备状态变更为移除。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/Gy1bf-MAROW2jL78hYB0aw/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_DISK_REMOVED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_disk_removed)替代。
  

  

- 值：usual.event.data.DISK_REMOVED

- 订阅者所需权限：ohos.permission.STORAGE_MANAGER，该权限仅系统应用可申请。

  

- 
COMMON_EVENT_DISK_UNMOUNTED(deprecated) （预留事件，暂未支持）提示外部存储设备状态变更为卸载。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/DVR5CQAATwemSKb2M32qfA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_DISK_UNMOUNTED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_disk_unmounted)替代。
  

  

- 值：usual.event.data.DISK_UNMOUNTED

- 订阅者所需权限：ohos.permission.STORAGE_MANAGER，该权限仅系统应用可申请。

  

- 
COMMON_EVENT_DISK_MOUNTED(deprecated) （预留事件，暂未支持）提示外部存储设备状态变更为挂载。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/XaK24UC5S8SQPq4tNh9uJg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_DISK_MOUNTED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_disk_mounted)替代。
  

  

- 值：usual.event.data.DISK_MOUNTED

- 订阅者所需权限：ohos.permission.STORAGE_MANAGER，该权限仅系统应用可申请。

  

- 
COMMON_EVENT_DISK_BAD_REMOVAL(deprecated) （预留事件，暂未支持）提示外部存储设备在挂载状态下被移除。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/va6If7paS_-UeEZTXRB1TA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_DISK_BAD_REMOVAL](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_disk_bad_removal)替代。
  

  

- 值：usual.event.data.DISK_BAD_REMOVAL

- 订阅者所需权限：ohos.permission.STORAGE_MANAGER，该权限仅系统应用可申请。

  

- 
COMMON_EVENT_DISK_UNMOUNTABLE(deprecated) （预留事件，暂未支持）提示外部存储设备在插卡情况下无法挂载。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/5ghq68d0QsK0iS9sw34Qug/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_DISK_UNMOUNTABLE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_disk_unmountable)替代。
  

  

- 值：usual.event.data.DISK_UNMOUNTABLE

- 订阅者所需权限：ohos.permission.STORAGE_MANAGER，该权限仅系统应用可申请。

  

- 
COMMON_EVENT_DISK_EJECT(deprecated) （预留事件，暂未支持）提示用户已作出弹出外部存储介质的操作（系统软件层面的交互操作，非直接物理弹出）。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/K09UMIJvRamcCkUzeBET-g/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_DISK_EJECT](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_disk_eject)替代。
  

  

- 值：usual.event.data.DISK_EJECT

- 订阅者所需权限：ohos.permission.STORAGE_MANAGER，该权限仅系统应用可申请。

  

- 
COMMON_EVENT_VISIBLE_ACCOUNTS_UPDATED(deprecated) （预留事件，暂未支持）提示账户发生可见性的更改。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/gcGXEYp7R0mIsmuOQp5ZUg/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_VISIBLE_ACCOUNTS_UPDATED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_visible_accounts_updated)替代。
  

  

- 值：usual.event.data.VISIBLE_ACCOUNTS_UPDATED

- 订阅者所需权限：ohos.permission.GET_APP_ACCOUNTS，该权限仅系统应用可申请。

  

- 
COMMON_EVENT_ACCOUNT_DELETED(deprecated) （预留事件，暂未支持）提示有账户被删除。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/v8oIpRPFSq6zNaub-qkbGA/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_ACCOUNT_DELETED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_account_deleted)替代。
  

  

- 值：usual.event.data.ACCOUNT_DELETED

- 订阅者所需权限：ohos.permission.INTERACT_ACROSS_LOCAL_ACCOUNTS，该权限仅系统应用可申请。

  

- 
COMMON_EVENT_FOUNDATION_READY(deprecated) （预留事件，暂未支持）提示foundation已准备好。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/YddD3p1RQwSjutOWqgkl8g/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_FOUNDATION_READY](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_foundation_ready)替代。
  

  

- 值：usual.event.data.FOUNDATION_READY

- 订阅者所需权限：ohos.permission.RECEIVER_STARTUP_COMPLETED（该权限仅系统应用可申请）

  

- 
COMMON_EVENT_AIRPLANE_MODE_CHANGED(deprecated) 提示设备飞行模式发生了切换。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/-4LcvPx-S7u8Ux2t_lz5iQ/note_3.0-zh-cn.png) 
 
从API version 7开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_AIRPLANE_MODE_CHANGED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_airplane_mode_changed10)替代。
  

  

- 值：usual.event.AIRPLANE_MODE

- 订阅者所需权限：无

  

- 
COMMON_EVENT_SPLIT_SCREEN(deprecated) 提示分屏。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/f5HA5a2OShapC3PQpD-J9w/note_3.0-zh-cn.png) 
 
从API version 8开始支持，从API version 9开始废弃，建议使用[COMMON_EVENT_SPLIT_SCREEN](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/commoneventmanager-definitions#common_event_split_screen)替代。
