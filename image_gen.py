from PIL import Image, ImageDraw, ImageFont
from datetime import datetime

def generate_schedule_image(user_data: dict) -> Image.Image:
    width = 800
    height = 1200
    background_color = (255, 255, 255)
    text_color = (255, 255, 255)
    font_size = 35
    header_font_size = 50
    line_height = 50
    margin_left = 50
    event_x_offset = 400  # Horizontal offset for event text
    start_y = 100  # Initial vertical position for events

    background_image_path = user_data.get("background_image")
    selected_font_name = user_data.get("selected_font", "arial.ttf")
    events = user_data.get("events", [])
    try:
        font = ImageFont.truetype(selected_font_name, font_size)
        header_font = ImageFont.truetype(selected_font_name, header_font_size)
    except OSError:
        font = ImageFont.truetype("arial.ttf", font_size)
        header_font = ImageFont.truetype("arial.ttf", header_font_size)

    if background_image_path:
        try:
            background_image = Image.open(background_image_path)
            bg_width, bg_height = background_image.size
            if bg_width < width or bg_height < height:
                width_ratio = width / bg_width
                height_ratio = height / bg_height
                scale_factor = max(width_ratio, height_ratio)  # Scale proportionally

                new_width = int(bg_width * scale_factor)
                new_height = int(bg_height * scale_factor)
                background_image = background_image.resize((new_width, new_height), Image.Resampling.LANCZOS)
                bg_width, bg_height = background_image.size

            left = (bg_width - width) / 2
            top = (bg_height - height) / 2
            right = (bg_width + width) / 2
            bottom = (bg_height + height) / 2

            background_image = background_image.crop((left, top, right, bottom))  # Crop to width and height
            image = background_image

        except FileNotFoundError:
            image = Image.new("RGB", (width, height), background_color)
    else:
        image = Image.new("RGB", (width, height), background_color)

    draw = ImageDraw.Draw(image)

    today = datetime.now().strftime("%d.%m.%Y")
    header_text = f"Расписание на {today}"
    header_text_width = draw.textlength(header_text, font=header_font)
    header_x = (width - header_text_width) / 2
    draw.text((header_x, 20), header_text, font=header_font, fill=text_color)

    y = start_y  
    sorted_events = sorted(events, key=lambda event: event.get("start_time", "24:00")) # sort to the correct order


    for event in sorted_events:
        start_time = event.get("start_time", "")
        end_time = event.get("end_time", "")
        event_name = event.get("name", "")

        if start_time:  
            time_range_text = f"{start_time}"
            if end_time:
                time_range_text += f"-{end_time}"

            draw.text((margin_left, y), time_range_text, font=font, fill=text_color)
            event_text = f"{event_name}"

            draw.text((event_x_offset, y), event_text, font=font, fill=text_color)  
            y += line_height 

    return image
