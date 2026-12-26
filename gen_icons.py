import os, re, glob

drawable_dir = r'D:/ANDROID/way/app/src/main/res/drawable'
avd_files = glob.glob(os.path.join(drawable_dir, 'avd_*.xml'))

# List of all other icon names referenced in the project that might need dummy vector drawables
extra_icons = [
    'ic_tile_off', 'ic_tile_on', 'ic_notification_vpn', 'ic_format_paint',
    'ic_error', 'ic_tune', 'ic_servers', 'ic_stats', 'ic_explore', 'ic_public',
    'ic_clock', 'ic_scan_delete', 'ic_cards_stack', 'ic_subscription',
    'ic_home_storage', 'ic_keep', 'ic_speed_normal', 'ic_brightness_auto',
    'ic_light_mode', 'ic_dark_mode', 'ic_wallpaper', 'ic_sticker',
    'ic_bottom_navigation', 'ic_call_to_action', 'ic_blur_on', 'ic_opacity',
    'ic_vibration', 'ic_do_not_touch', 'ic_visibility_off', 'ic_apps',
    'ic_leak_add', 'ic_happ', 'ic_incy', 'ic_block', 'ic_device',
    'ic_directions', 'ic_way_mark', 'ic_language', 'ic_launcher_fg_dark',
    'ic_directions_alt', 'ic_database', 'ic_touch_app', 'ic_contrast',
    'ic_zoom_in', 'ic_waving_hand', 'ic_sort', 'ic_speed_2', 'ic_telegram',
    'ic_swap_horizontal', 'ic_arrow_forward', 'ic_chevron_right',
    'ic_content_copy', 'ic_content_paste', 'ic_qr_code_scanner',
    'ic_upload_file', 'ic_add', 'ic_edit', 'ic_delete', 'ic_download',
    'ic_close', 'ic_check', 'ic_arrow_back', 'ic_settings', 'ic_search',
    'ic_pause', 'ic_power', 'ic_renew', 'ic_home', 'ic_home_fill',
    'ic_appearance', 'ic_appearance_fill', 'ic_info', 'ic_info_fill',
    'ic_visibility', 'ic_visibility_fill'
]

dummy_vector = '''<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
    <path
        android:fillColor="@android:color/white"
        android:pathData="M12,2A10,10 0 0,1 22,12A10,10 0 0,1 12,22A10,10 0 0,1 2,12A10,10 0 0,1 12,2Z"/>
</vector>'''

for avd in avd_files:
    basename = os.path.basename(avd)
    name = basename[4:-4] # remove avd_ and .xml
    with open(avd, 'r', encoding='utf-8') as f:
        content = f.read()
    paths = re.findall(r'pathData="([^"]+)"', content)
    if not paths:
        continue

    clean_name = name.replace('_select', '')
    ic_path = os.path.join(drawable_dir, f'ic_{clean_name}.xml')
    if not os.path.exists(ic_path):
        vector_content = f'''<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="960"
    android:viewportHeight="960">
    <path
        android:fillColor="@android:color/white"
        android:pathData="{paths[0]}"/>
</vector>'''
        with open(ic_path, 'w', encoding='utf-8') as f:
            f.write(vector_content)
        print(f'Created {ic_path}')

    if len(paths) > 1 and '_select' in name:
        fill_path = os.path.join(drawable_dir, f'ic_{clean_name}_fill.xml')
        if not os.path.exists(fill_path):
            vector_content = f'''<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="960"
    android:viewportHeight="960">
    <path
        android:fillColor="@android:color/white"
        android:pathData="{paths[1]}"/>
</vector>'''
            with open(fill_path, 'w', encoding='utf-8') as f:
                f.write(vector_content)
            print(f'Created {fill_path}')

# Ensure all extra icons exist
for icon in extra_icons:
    p = os.path.join(drawable_dir, f'{icon}.xml')
    if not os.path.exists(p):
        with open(p, 'w', encoding='utf-8') as f:
            f.write(dummy_vector)
        print(f'Created dummy {p}')
