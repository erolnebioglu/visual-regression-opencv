import cv2
import os

def compare_images(design_path, actual_path, output_name):
   
    design = cv2.imread(design_path)
    actual = cv2.imread(actual_path)

    if design is None or actual is None:
        print(f" HATA: Dosya okunamadı: {design_path} veya {actual_path}")
        return

    
    actual = cv2.resize(actual, (design.shape[1], design.shape[0]))

    
    design_gray = cv2.cvtColor(design, cv2.COLOR_BGR2GRAY)
    actual_gray = cv2.cvtColor(actual, cv2.COLOR_BGR2GRAY)

   
    diff = cv2.absdiff(design_gray, actual_gray)
    _, thresh = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)

 
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for contour in contours:
        x, y, w, h = cv2.boundingRect(contour)
        cv2.rectangle(actual, (x, y), (x + w, y + h), (0, 0, 255), 2)

    os.makedirs("output", exist_ok=True)
    output_path = f"output/diff_{output_name}.png"
    cv2.imwrite(output_path, actual)

  
    total_pixels = design_gray.shape[0] * design_gray.shape[1]
    non_zero = cv2.countNonZero(thresh)
    diff_percent = (non_zero / total_pixels) * 100

    print(f" [{output_name}] Fark oranı: %{diff_percent:.2f}")
    if diff_percent > 2:
        print(" Uyum yok – Tasarımla farklılık var.")
    else:
        print(" Uyumlu – Tasarıma büyük ölçüde benzer.")





def compare_login_screen():
    compare_images(
        design_path="design/Screenshot_1.png",
        actual_path="screenshots/Screenshot_1.png",
        output_name="login"
    )

def compare_profile_screen():
    compare_images(
        design_path="design/profile_building_6.png",
        actual_path="screenshots/profile_building_6.png",
        output_name="profile"
    )

def compare_settings_screen():
    compare_images(
        design_path="design/fark.png",
        actual_path="screenshots/fark.png",
        output_name="settings"
    )




compare_login_screen()
compare_profile_screen()
compare_settings_screen()
