import numpy as np
import os, faiss, json
from dotenv import load_dotenv
from pymongo import MongoClient
from fastapi import FastAPI, Query
from typing import Dict,Any, Optional, List
from sentence_transformers import SentenceTransformer, CrossEncoder



data = [
    # 1
    {
        "id": "PROD-20251121100046-A15235",
        "category_id": "electronics-CAT-20251121093931-11CD54",
        "created_at": "null",
        "product_code": "APL-1",
        "stock": 100,
        "max_retail_price": 100000,
        "name": "MacBook Air (13-inch, M3, 2024)",
        "manufacturer_id": "MAN-20251121100851-AD6FB8",
        "images": ["https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1763719246-33e5c5b6-a1a3-4492-a20c-6d599f907ba3.webp"],
        "is_active": "true",
        "description": "The MacBook Air 13-inch (M3) combines premium design with powerful modern hardware and is available in four sleek finishes: Silver, Starlight, Space Grey, and Midnight. It is powered by the Apple M3 chip, featuring an 8-core CPU with four performance and four efficiency cores, an 8-core or configurable 10-core GPU with hardware-accelerated ray tracing, and a 16-core Neural Engine with 100GB/s memory bandwidth. The stunning 13.6-inch Liquid Retina display offers a resolution of 2560×1664, 500 nits brightness, wide colour (P3), True Tone, and support for one billion colours. Storage begins at 256GB SSD, configurable up to 2TB, with memory options starting at 8GB unified memory, expandable to 24GB. The laptop delivers impressive battery life, offering up to 18 hours of Apple TV playback or 15 hours of wireless web usage, supported by a 52.6-watt-hour battery and MagSafe 3 charging. Despite its slim design (only 1.13 cm thin and weighing 1.24 kg), it includes essential expansion options such as two Thunderbolt/USB-4 ports, a 3.5mm headphone jack, and support for external displays — one 6K display at 60Hz, or a second external display when used in clamshell mode. The MacBook Air also enhances the multimedia experience with a four-speaker sound system, Spatial Audio support, a three-mic array with beamforming, and a 1080p FaceTime HD camera backed by advanced image signal processing. Connectivity includes Wi-Fi 6E and Bluetooth 5.3. The backlit Magic Keyboard features Touch ID and a Force Touch trackpad for precise input. Running on macOS Sequoia, it offers seamless productivity, Apple Intelligence features, iPhone Mirroring, and full support for accessibility tools like Voice Control, VoiceOver, Zoom, and Switch Control. Built with sustainability in mind, the device uses high levels of recycled materials, comes in mostly fiber-based packaging, and supports Apple’s wider environmental commitment. The MacBook Air includes the laptop itself, a USB-C to MagSafe 3 cable, and either a 30W or 35W USB-C power adapter depending on configuration, with optional upgrades including a 70W fast charger and increased RAM or storage.",
        "price": 98000,
        "thumbnail": "https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1763719246-33e5c5b6-a1a3-4492-a20c-6d599f907ba3.webp",
        "image_count": 1
    },
    # 2
    {
        "id": "PROD-20251121100458-BF7F0F",
        "category_id": "electronics-CAT-20251121093931-11CD54",
        "created_at": "null",
        "product_code": "APL-2",
        "stock": 200,
        "max_retail_price": 138000,
        "name": "iPhone 17 Pro Max",
        "manufacturer_id": "MAN-20251201114442-B3C4D3",
        "images": ["https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1763719498-9de98a0c-b356-42df-8b68-25e65de5bd8b.webp"],
        "is_active": "true",
        "description": "The iPhone 17 Pro Max is Apple’s most advanced flagship, introduced in 2025 with a premium aluminium unibody build and Ceramic Shield 2 protection on both the front and back. Available in Silver, Cosmic Orange, and Deep Blue, it features a stunning 6.9-inch Super Retina XDR OLED display with ProMotion technology up to 120Hz, HDR, Always-On display, Dynamic Island, and up to 3,000 nits peak outdoor brightness. Powered by the next-generation A19 Pro chip with hardware-accelerated ray tracing and a 16-core Neural Engine, the device is deeply integrated with Apple Intelligence, enabling next-level on-device AI with enhanced privacy. The camera system includes a powerful 48MP Pro Fusion quad-camera setup, featuring Main, Ultra-Wide, and a tetraprism Telephoto lens supporting up to 16x optical-quality zoom, Spatial photography, ProRAW, Apple Log 2, and 4K 120 fps ProRes video recording. The 18MP Center Stage front camera supports 4K video, autofocus, enhanced low-light performance, and Pro features typically found only in rear systems. The phone delivers exceptional endurance with up to 37 hours of video playback, fast charging via USB-C or MagSafe, and supports Qi2 wireless charging up to 25W. With IP68 durability, Wi-Fi 7, Bluetooth 6, 5G support, dual SIM (nano-SIM + eSIM), second-generation Ultra Wideband, precision GPS (including NavIC), and an Action Button with customisable functions, the iPhone 17 Pro Max is built for both productivity and creativity. It includes advanced safety features such as Crash Detection, Emergency SOS via satellite, and Roadside Assistance via satellite, ensuring peace of mind in critical moments. Running on iOS, it offers powerful built-in apps, privacy-first design, Face ID authentication, and extensive accessibility features like Voice Control, Eye Tracking, Personal Voice, and more. Storage options range from 256GB up to 2TB, and every unit ships with a USB-C charging cable only, supporting Apple’s environmental goals with recycled materials and fully fibre-based packaging as part of Apple's 2030 carbon-neutral initiative.",
        "price":135000,
        "thumbnail": "https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1763719498-9de98a0c-b356-42df-8b68-25e65de5bd8b.webp",
        "image_count": 1
    },
    # 3
    {
        "id": "PROD-20251121100659-63D4F4",
        "category_id": "food-CAT-20251121093712-0BA301",
        "created_at": "null",
        "product_code": "MSL01",
        "stock": 96,
        "max_retail_price": 169,
        "name": "Kellogg's Muesli Crunchy Fruit and Nut 240g",
        "manufacturer_id": "MAN-20251117040925-A32E28",
        "images": ["https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1763719619-825d26d9-245f-4217-b2f1-f222d4d49966.webp"],
        "is_active": "true",
        "description": "Kellogg’s Muesli Crunchy Fruit and Nut 240g is a wholesome and energy-rich breakfast cereal made from a nutritious blend of five toasted grains—wheat, oats, corn, barley, and rice—combined with premium dried fruits and crunchy nuts for a perfect balance of taste, texture, and nutrition. Each bite includes naturally sweet raisins, flavorful fruit chunks, and rich almonds and cashews, making it a delicious and satisfying start to your day. High in fiber, a good source of protein, and packed with essential vitamins and minerals, this muesli supports digestion, sustained energy, and overall wellness, with no artificial colors or flavors. Enjoy it with cold or warm milk, yogurt, or simply as a crunchy snack, making it an ideal healthy and convenient meal option for busy mornings.",
        "price": 144,
        "thumbnail": "https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1763719619-825d26d9-245f-4217-b2f1-f222d4d49966.webp",
        "image_count": 1
    },
    # 4
    {
        "id": "PROD-20251121101055-306893",
        "category_id": "food-CAT-20251121093712-0BA301",
        "created_at": "null",
        "product_code": "KLG01",
        "stock": 100,
        "max_retail_price": 207,
        "name": "Corn Flakes Kellogg's",
        "manufacturer_id": "MAN-20251121084325-E8B6CB",
        "images": ["https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1763719855-24d9f6a2-249e-4ffa-91e2-8957a89eef80.webp"],
        "is_active": "false",
        "description": "Kellogg’s Corn Flakes is a classic, crispy, and golden-toasted breakfast cereal made from the finest quality corn, offering a light and delicious start to your morning. Each flake is carefully cooked and toasted to deliver the perfect crunch, making it a refreshing and wholesome option for all ages. Rich in essential vitamins and minerals, low in fat, and free from artificial colors and flavors, Kellogg’s Corn Flakes provides a nutritious and energizing breakfast that supports your daily wellness. Enjoy it with cold milk, warm milk, or your favorite toppings like fruits and nuts for a tasty and satisfying meal anytime.",
        "price": 152,
        "thumbnail": "https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1763719855-24d9f6a2-249e-4ffa-91e2-8957a89eef80.webp",
        "image_count": 1
    },
    # 5
    {
        "id": "PROD-20251121101232-00AE3C",
        "category_id": "electronics-CAT-20251121093931-11CD54",
        "created_at": "null",
        "product_code": "APL-3",
        "stock": 577,
        "max_retail_price": 50000,
        "name": "AirPods Max",
        "manufacturer_id": "MAN-20251201114442-B3C4D3",
        "images": ["https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1763719952-749316af-0f76-4f00-a7b1-9dde5d637e78.webp"],
        "is_active": "true",
        "description": "The Apple AirPods Max are premium over-ear headphones engineered with a custom Apple-designed dynamic driver, Active Noise Cancellation, Transparency mode, Adaptive EQ, and support for Personalised Spatial Audio with dynamic head tracking for an immersive listening experience. Each earcup features an Apple H1 chip, along with a suite of sensors including optical, position and case-detect sensors, an accelerometer in each ear cup, and a gyroscope in the left ear cup. The headphones use a total of nine microphones—eight dedicated to noise cancellation and three for voice pickup—to ensure crystal-clear audio and call performance. Audio and playback controls are managed via the Digital Crown, which supports volume adjustment, media controls, call management, Siri activation, and mode switching through the dedicated noise control button or hands-free “Hey Siri.” The lightweight build features a breathable canopy and comfortable cushions, weighing 386.2g, with the Smart Case adding 134.5g. AirPods Max deliver up to 20 hours of listening or movie playback with ANC and Spatial Audio enabled, and a quick 5-minute charge provides approximately 1.5 hours of use via USB-C. They connect using Bluetooth 5.0 and are compatible across Apple devices with the latest software, while also functioning as standard Bluetooth headphones on non-Apple devices. Designed with sustainability in mind, they incorporate multiple recycled materials and come in fibre-based packaging, reflecting Apple’s environmental commitments.",
        "price": 50000,
        "thumbnail": "https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1763719952-749316af-0f76-4f00-a7b1-9dde5d637e78.webp",
        "image_count": 1
    },
    # 6
    {
        "id": "PROD-20251121102633-D6164F",
        "category_id": "fruits-veg-CAT-20251121094844-FE09D6",
        "created_at": "null",
        "product_code": "FR01",
        "stock": 100,
        "max_retail_price": 55,
        "name": "Strawberry Box 250 Gm",
        "manufacturer_id": "MAN-20251121084325-E8B6CB",
        "images": ["https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1763789757-7b202c8e-0d37-4e3f-9f48-781aadf71686.webp"],
        "is_active": "true",
        "description": "Strawberry Box 250g contains fresh, juicy, and naturally sweet strawberries handpicked for their bright color, firm texture, and rich flavor. Packed with essential vitamins, antioxidants, and nutrients, these strawberries are perfect for boosting immunity, improving skin health, and adding a refreshing touch to your meals. Ideal for snacking, making smoothies, topping desserts, or adding to salads, this 250g box delivers premium-quality berries that are delicious, healthy, and ready to enjoy.",
        "price": 50,
        "thumbnail": "https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1763789757-7b202c8e-0d37-4e3f-9f48-781aadf71686.webp",
        "image_count": 1
    },
    # 7
    {
        "id": "PROD-20251121102218-711982",
        "category_id": "electronics-CAT-20251121093931-11CD54",
        "created_at": "null",
        "product_code": "AC-1",
        "stock": 577,
        "max_retail_price": 32000,
        "name": "LG 1.5 Ton 5 Star DUAL Inverter Split AC",
        "manufacturer_id": "MAN-20251120092551-458D7D",
        "images": ["https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1763720538-41d41c11-77f4-4f5d-b6ba-4d2ebc721d2f.webp"],
        "is_active": "true",
        "description": "The LG 1.5 Ton 5 Star Split AC with Dual Inverter Compressor delivers efficient, powerful, and quiet cooling performance, making it ideal for medium-sized rooms ranging from 111 to 150 sq. ft. Built to perform even in extreme temperatures up to 55°C, it offers a high cooling capacity of 5000W, 4-way air swing, and long airflow reach of up to 15 meters. With a 5-Star Energy Rating, ISEER value of 5.20, and annual power consumption of just 744.75 units, it ensures excellent energy savings. This AC is equipped with advanced features like AI+ Convertible 6-in-1 cooling, Energy Manager+, VIRAAT mode, Voice control with Alexa and Google Assistant, and smart connectivity through LG ThinQ (Wi-Fi). The Copper condenser with Ocean Black Protection enhances durability and prevents corrosion for long-lasting performance. The HD Filter with Anti-Virus protection, HimClean feature, Dehumidifier, Monsoon Comfort mode, Auto Clean, and Comfort Air settings ensure clean, comfortable airflow year-round. Operating without a stabilizer in the 120V–290V range, it also features smart diagnosis, mute mode, sleep mode, and LED magic display. The unit comes with a 1-year comprehensive warranty, 5 years on PCB and motor, and 10-year warranty on compressor, along with R32 refrigerant for improved environmental safety. The box includes the indoor and outdoor units, 3m copper connecting pipe, remote, manual and warranty documents.",
        "price": 30000,
        "thumbnail": "https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1763720538-41d41c11-77f4-4f5d-b6ba-4d2ebc721d2f.webp",
        "image_count": 1
    },
    # 8
    {
        "id": "PROD-20251124111947-3697B4",
        "category_id": "food-CAT-20251121093712-0BA301",
        "created_at": "null",
        "product_code": "IN234",
        "stock": 10,
        "max_retail_price": 100,
        "name": "Ice Cream",
        "manufacturer_id": "MAN-20251121084325-E8B6CB",
        "images": ["https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1763983187-1937ef10-3cde-45bf-a916-4ef6368d66fe.webp"],
        "is_active": "true",
        "description": "Ice cream is more than just a dessert — it’s an experience of pure indulgence and joy. Crafted from rich cream, fresh milk, and the finest ingredients, ice cream offers a smooth, velvety texture that melts perfectly on the tongue, creating a symphony of flavor with every bite. Whether it’s the classic simplicity of vanilla, the deep richness of chocolate, or bold and playful flavors like strawberry cheesecake, cookies and cream, or mint chocolate chip, ice cream has the ability to spark happiness in all ages. Every scoop carries a sense of nostalgia — from childhood summer days, celebrations, and late-night cravings, to shared moments with family and friends. Served in a crisp waffle cone, a chilled cup, or layered into milkshakes, sundaes, and floats, ice cream transforms ordinary moments into delicious memories. What makes ice cream truly special is its universal appeal. It brings comfort and excitement, offering both traditional tastes and creative, gourmet combinations. From smooth and creamy textures to crunchy mix-ins like nuts, caramel swirls, fudge ribbons, or fruit chunks, every variation tells its own story. More than a frozen treat, ice cream symbolizes happiness, comfort, and celebration. It’s a treat that never goes out of style — always refreshing, always satisfying, and always ready to make life a little sweeter.",
        "price": 99,
        "thumbnail": "https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1763983187-1937ef10-3cde-45bf-a916-4ef6368d66fe.webp",
        "image_count": 1
    },
    # 9
    {
        "id": "PROD-20251121104635-C3368D",
        "category_id": "fruits-veg-CAT-20251121094844-FE09D6",
        "created_at": "null",
        "product_code": "WTD",
        "stock": 25,
        "max_retail_price": 183,
        "name": "Water melon 1pcs",
        "manufacturer_id": "MAN-20251121084325-E8B6CB",
        "images": [
            "https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1763721995-d0b31b77-4df7-465b-b71c-3684d7292ecb.webp",
            "https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1763721995-e1e8ecea-d150-4a2d-b697-956a7cddfa63.webp"
        ],
        "is_active": "true",
        "description": "Watermelon is beneficial for hydration and provides essential nutrients like vitamins A and C, potassium, and antioxidants such as lycopene",
        "price": 177,
        "thumbnail": "https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1763721995-d0b31b77-4df7-465b-b71c-3684d7292ecb.webp",
        "image_count": 2
    },
    # 10
    {
        "id": "PROD-20251126054757-94B3B1",
        "category_id": "fruits-veg-CAT-20251121094844-FE09D6",
        "created_at": "2025-11-26T05:47:58.509498",
        "product_code": "APL100",
        "stock": 100,
        "max_retail_price": 250,
        "name": "Apple Box",
        "manufacturer_id": "MAN-20251121084325-E8B6CB",
        "images": ["https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1764136078-371aec32-6aee-4eba-80a4-2bd33d7d42ae.webp"],
        "is_active": "true",
        "description": "Apple Box contains fresh, crisp, and premium-quality apples selected for their bright color, natural sweetness, and juicy texture. Rich in vitamins, fiber, and antioxidants, these apples support overall wellness while offering a delicious and healthy snacking option. Perfect for eating fresh, juicing, adding to salads, or using in desserts, this box provides nutritious, versatile, and ready-to-enjoy apples suitable for everyday consumption.",
        "price": 200,
        "thumbnail": "https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1764136078-371aec32-6aee-4eba-80a4-2bd33d7d42ae.webp",
        "image_count": 1
    },
    # 11
    {
        "id": "PROD-20251126165619-270414",
        "category_id": "food-CAT-20251121093712-0BA301",
        "created_at": "2025-11-26T16:56:20.137344",
        "product_code": "IN234t",
        "stock": 0,
        "max_retail_price": 100,
        "name": "Chocolate Cake",
        "manufacturer_id": "MAN-20251121084325-E8B6CB",
        "images": ["https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1764176180-2120b306-b901-4987-b066-b8e75497d492.webp"],
        "is_active": "true",
        "description": "Indulge in our rich and moist chocolate cake, crafted with premium cocoa and layered with smooth, velvety chocolate ganache. Each slice melts in your mouth with a perfect balance of sweetness and deep chocolate flavor. Topped with glossy chocolate glaze and delicate chocolate curls, this cake is a true delight for chocolate lovers. Perfect for celebrations or simply treating yourself—every bite is pure happiness.",
        "price": 100,
        "thumbnail": "https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1764176180-2120b306-b901-4987-b066-b8e75497d492.webp",
        "image_count": 1
    },
    # 12
    # {
    #     "id": "PROD-20251128101815-1E4838",
    #     "category_id": "fruits-veg-CAT-20251121094844-FE09D6",
    #     "created_at": "2025-11-28T10:18:18.715734",
    #     "product_code": "IBLJ67",
    #     "stock": 22,
    #     "max_retail_price": 10,
    #     "name": "Water Bottle",
    #     "manufacturer_id": "MAN-20251121100851-AD6FB8",
    #     "images": ["https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1764325095-4d260743-6ab1-4e21-8125-edaf747943dc.webp"],
    #     "is_active": "true",
    #     "description": "The bottle for water",
    #     "price": 10,
    #     "thumbnail": "https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1764325095-4d260743-6ab1-4e21-8125-edaf747943dc.webp",
    #     "image_count": 1
    # }
    ]

    


load_dotenv()
mongo_url=os.getenv("mongo_url")
client=MongoClient(mongo_url)
# db=client['sample_mflix']
# product_collection=db['product']

app=FastAPI()

model = SentenceTransformer("Qwen/Qwen3-Embedding-0.6B")
rerank_model = CrossEncoder("BAAI/bge-reranker-base")

INDEX_FILE = "index.faiss"
ID_MAP_FILE = "id_map.json"

def to_text(rec):
    return f"{rec['name']} {rec['description']} {rec['product_code']} {rec['category_id']}"


# ---------------------------------------------------------------------------------------
# List all Databases
# ---------------------------------------------------------------------------------------

@app.get("/databases")
def list_databases():
    dbs=client.list_database_names()
    return{
        "total_databases":len(dbs),
        "databases":dbs
    }

# -----------------------------------------------------------------------------------------
# Show Collections inside a Databases
# -----------------------------------------------------------------------------------------
@app.get("/collections")
def list_collections(database_name:str=Query(...,descriptions="Database name")):
    db=client[database_name]
    collections=db.list_collection_names()
    return {
        "databases":database_name,
        "total_collections":len(collections),
        "collections":collections
    }
# --------------------------------------------------------------------------------------
# create a collection
# ----------------------------------------------------------------------------------

@app.post("/create_collection")
def create_collection(database_name:str,collection_name:str):
    db=client[database_name]
    if collection_name in db.list_collection_names():
        return {
            "message":"Collection already exists",
            "database":database_name,
            "collection":collection_name
        }
    db.create_collection(collection_name)
    return {
        "message":"Collection created successfully",
        "database":database_name,
        "collection":collection_name
    }

# ----------------------------------------------------------------------------------------
# Delete a collection
# -----------------------------------------------------------------------------------------

@app.delete("/delete_collection")
def delete_collection(database_name:str,collection_name:str):
    if database_name not in client.list_database_names():
        return {
            "error":"Database does not exist",
            "database":database_name
        }
    db=client[database_name]
    if collection_name not in db.list_collection_names():
        return {
            "error":"Collection does not exist",
            "database":database_name,
            "collection":collection_name
        }
    db[collection_name].drop()
    return {
        "message":"Collection deleted Successfully"
    }



# ------------------------------------------------------------------------------------------
# Adding data to collection
# ------------------------------------------------------------------------------------------

@app.post("/Add_data")
def Add_data(database_name:str="sample_mflix",collection:str="product"):
    db=client[database_name]
    product_collection=db[collection]
    embeddings = []
    id_map = {}
    records=data

    for idx, rec in enumerate(records):
        text = to_text(rec)

        emb = model.encode(
            text,
            normalize_embeddings=True
        ).astype("float32")

        embeddings.append(emb)

        product_collection.insert_one(rec)

        id_map[idx] = rec["id"]

    json.dump(id_map, open(ID_MAP_FILE, "w"))

    embeddings = np.array(embeddings).astype("float32")
    dim = embeddings.shape[1]

    index = faiss.IndexFlatIP(dim)
    index.add(embeddings)

    faiss.write_index(index, INDEX_FILE)

    return {"Message":"Vector DB built successfully","records_stored":len(records)}


# ----------------------------------------------------------------------
# Insert a new individual data
# ---------------------------------------------------------------------

@app.post("/add_new_data")
def add_new_data(
    id: str,
    category_id: str,
    created_at: Optional[str],
    product_code: str,
    stock: int,
    max_retail_price: int,
    name: str,
    manufacturer_id: str,
    is_active: bool,
    description: str,
    price: int,
    thumbnail: str,
    image_count: int,
    images: List[str] = Query(...),
    database_name: str = "sample_mflix",
    collection: str = "product"
):
    db = client[database_name]
    product_collection = db[collection]

    if product_collection.find_one({"id": id}):
        return {"message": f"Record with ID '{id}' already exists"}
    record = {
        "id": id,
        "category_id": category_id,
        "created_at": created_at,
        "product_code": product_code,
        "stock": stock,
        "max_retail_price": max_retail_price,
        "name": name,
        "manufacturer_id": manufacturer_id,
        "images": images,
        "is_active": is_active,
        "description": description,
        "price": price,
        "thumbnail": thumbnail,
        "image_count": image_count
    }
    product_collection.insert_one(record)
    text = f"{name} {description} {product_code} {category_id}"
    emb = model.encode(text, normalize_embeddings=True).astype("float32")

    index = faiss.read_index(INDEX_FILE)
    id_map = json.load(open(ID_MAP_FILE))

    new_idx = len(id_map)
    id_map[str(new_idx)] = id

    json.dump(id_map, open(ID_MAP_FILE, "w"))
    index.add(np.expand_dims(emb, 0))
    faiss.write_index(index, INDEX_FILE)

    return {
        "message": "Inserted successfully",
        "product_id": id
    }

# ---------------------------------------------------------------------
# Updating data
# --------------------------------------------------------------------

@app.put("/update_data")
def update_data(
    id: str,
    category_id: Optional[str] = None,
    created_at: Optional[str] = None,
    product_code: Optional[str] = None,
    stock: Optional[int] = None,
    max_retail_price: Optional[int] = None,
    name: Optional[str] = None,
    manufacturer_id: Optional[str] = None,
    is_active: Optional[bool] = None,
    description: Optional[str] = None,
    price: Optional[int] = None,
    thumbnail: Optional[str] = None,
    image_count: Optional[int] = None,
    images: Optional[List[str]] = None,
    database_name: str = "sample_mflix",
    collection: str = "product"
):
    db = client[database_name]
    product_collection = db[collection]

    record = product_collection.find_one({"id": id})
    if not record:
        return {"message": f"ID '{id}' not found"}

    updates = {
        "category_id": category_id,
        "created_at": created_at,
        "product_code": product_code,
        "stock": stock,
        "max_retail_price": max_retail_price,
        "name": name,
        "manufacturer_id": manufacturer_id,
        "is_active": is_active,
        "description": description,
        "price": price,
        "thumbnail": thumbnail,
        "image_count": image_count,
        "images": images
    }

    final_updates = {k: v for k, v in updates.items() if v is not None}
    product_collection.update_one(
        {"id": id},
        {"$set": final_updates}
    )
    if name or description:
        text = f"{record.get('name', '')} {record.get('description', '')}"
        emb = model.encode(text, normalize_embeddings=True).astype("float32")

        index = faiss.read_index(INDEX_FILE)
        id_map = json.load(open(ID_MAP_FILE))

        target_idx = next(k for k, v in id_map.items() if v == id)
        index.reconstruct(int(target_idx))[:] = emb
        faiss.write_index(index, INDEX_FILE)

    return {
        "message": "Updated successfully",
        "updated_fields": final_updates
    }
# ------------------------------------------------------------------------
# delete data
# ----------------------------------------------------------------------

@app.delete("/delete_data")
def delete_data(
    id: str,
    database_name: str = "sample_mflix",
    collection: str = "product"
):
    db = client[database_name]
    product_collection = db[collection]

    result = product_collection.delete_one({"id": id})

    if result.deleted_count == 0:
        return {"message": f"No record found for ID '{id}'"}
    index = faiss.read_index(INDEX_FILE)
    id_map = json.load(open(ID_MAP_FILE))

    target_idx = None
    for k, v in id_map.items():
        if v == id:
            target_idx = int(k)
            break

    if target_idx is not None:
        index.remove_ids(np.array([target_idx], dtype="int64"))
        del id_map[str(target_idx)]
        json.dump(id_map, open(ID_MAP_FILE, "w"))
        faiss.write_index(index, INDEX_FILE)

    return {"message": f"Record with ID '{id}' deleted successfully"}

# ----------------------------------------------------------------------
# Search Query
# ----------------------------------------------------------------------

@app.get("/search")
def query(
    database_name:str="sample_mflix",
    collection:str="product",
    query: str=Query(...),
    top_k: int = 5,
    rerank: Optional[bool] = False,
    filter: Optional[str] = Query(None, description="Filter in key:value JSON format")
):
    db=client[database_name]
    product_collection=db[collection]
    index = faiss.read_index(INDEX_FILE)
    id_map = json.load(open(ID_MAP_FILE))

    q_emb = model.encode(query, normalize_embeddings=True).astype("float32")
    q_emb = np.expand_dims(q_emb, axis=0)
    scores, ids = index.search(q_emb, top_k * 10)
    filter_dict = None
    if filter:
        import json as js
        filter_dict = js.loads(filter)

    results = []

    for score, idx in zip(scores[0], ids[0]):
        if idx == -1:
            continue

        rec_id = id_map[str(idx)]
        record = product_collection.find_one({"id": rec_id}, {"_id": 0})
        if filter_dict:
            match = True
            for key, value in filter_dict.items():
                if str(record.get(key)) != str(value):
                    match = False
                    break
            if not match:
                continue

        results.append({
            "score": float(score),
            "id": rec_id,
            "metadata": record
        })

        if not rerank and len(results) == top_k:
            break

    if rerank and results:
        texts = [to_text(c["metadata"]) for c in results]
        pairs = [[query, t] for t in texts]
        rr_scores = rerank_model.predict(pairs)
        for c, r in zip(results, rr_scores):
            c["rerank_score"] = float(r)
        results.sort(key=lambda x: x["rerank_score"], reverse=True)
        results = results[:top_k]

    return {"results": results}
