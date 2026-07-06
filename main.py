# pip install pinecone
# pip install "fastapi[standard]"
# pip install python-dotenv

# Imports and setup
import os
from fastapi import FastAPI, Query
from pydantic import BaseModel
from dotenv import load_dotenv
from typing import List, Optional, Dict, Any
from pinecone import Pinecone, ServerlessSpec


# Loading API key
load_dotenv()
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
if not PINECONE_API_KEY:
    raise ValueError("Missing PINECONE_API_KEY")

# Initialize pinecone client and fastapi app
pc = Pinecone(api_key=PINECONE_API_KEY)
app = FastAPI(title="Pinecone Hybrid Search API")


# Data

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
    {
        "id": "PROD-20251128101815-1E4838",
        "category_id": "fruits-veg-CAT-20251121094844-FE09D6",
        "created_at": "2025-11-28T10:18:18.715734",
        "product_code": "IBLJ67",
        "stock": 22,
        "max_retail_price": 10,
        "name": "Water Bottle",
        "manufacturer_id": "MAN-20251121100851-AD6FB8",
        "images": ["https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1764325095-4d260743-6ab1-4e21-8125-edaf747943dc.webp"],
        "is_active": "true",
        "description": "The bottle for water",
        "price": 10,
        "thumbnail": "https://greens-hyper-images.s3.ap-south-1.amazonaws.com/products/1764325095-4d260743-6ab1-4e21-8125-edaf747943dc.webp",
        "image_count": 1
    }
    ]



# Pydantic Model


class DataRecord(BaseModel):
    id: str
    category_id: str
    created_at: Optional[str]
    product_code: str
    stock: int
    max_retail_price: int
    name: str
    manufacturer_id: str
    images: List[str]
    is_active: bool
    description: str
    price: int
    thumbnail: str
    image_count: int






# List the index name
@app.get("/index")
def list_index():
    response= pc.list_indexes()
    index_name=list(response.names())
    return {"index":index_name}


# Create a new pinecone index
@app.post("/create_index")
def create_index(index_name: str,dimension: int = 1024,metric: str = "dotproduct",cloud: str = "aws",region: str = "us-east-1"):
    if pc.has_index(index_name):
        return {"message": f"Index '{index_name}' already exists."}

    pc.create_index(name=index_name,
        vector_type="dense",
        dimension=dimension,
        metric=metric,
        spec=ServerlessSpec(cloud=cloud, region=region)
    )
    return {"message": f"Index '{index_name}' created successfully."}

# Delete an index
@app.delete("/delete_index")
def delete_index(index_name:str):
        indexes=pc.list_indexes().names()
        if index_name not in indexes:
            return {"messages":f"Index '{index_name}' does not exist."}
        pc.delete_index(index_name)
        return {"message":f"Index '{index_name}' deleted successfully."}


# Get all data from an index
@app.get("/get_data")
def get_data(index_name: str, namespace: str = "example-namespace"):
        index = pc.Index(index_name)
        vector_ids = []
        for batch in index.list(namespace=namespace):
            vector_ids.extend(batch)

        if not vector_ids:
            return "No Record."

        fetch_result = index.fetch(ids=vector_ids, namespace=namespace)

        records = [
            {
                "id": vid,
                "metadata": fetch_result.vectors[vid].metadata,
            }
            for vid in fetch_result.vectors
        ]

        return {
            "index_name": index_name,
            "namespace": namespace,
            "total_count": len(records),
            "records": records
        }


# Upsert dataset
@app.post("/upsert_data")
def upsert_data(index_name: str,namespace:str="example-namespace"):
    index = pc.Index(index_name)

    texts=[d.get("description") or d.get("name") for d in data]
    dense_emb = pc.inference.embed(
        model="llama-text-embed-v2",
        inputs=texts,
        parameters={"input_type": "passage", "truncate": "END"}
    )

    sparse_emb = pc.inference.embed(
        model="pinecone-sparse-english-v0",
        inputs=texts,
        parameters={"input_type": "passage", "truncate": "END"}
    )

    vectors = []
    for d, de, se in zip(data, dense_emb, sparse_emb):
        vectors.append({
            "id": d["id"],
            "values": de["values"],
            "sparse_values": {
                "indices": se["sparse_indices"],
                "values": se["sparse_values"]
            },
            "metadata": {
                "category_id": d.get("category_id"),
                "created_at": d.get("created_at") or "",   
                "product_code": d.get("product_code"),
                "stock": d.get("stock"),
                "max_retail_price": d.get("max_retail_price"),
                "name": d.get("name"),                    
                "manufacturer_id": d.get("manufacturer_id"),
                "images": [", ".join(f'{i}:\'{url}\'' for i, url in enumerate(d.get("images", [])))],           
                "is_active": d.get("is_active"),            
                "description": d.get("description"),
                "price": d.get("price"),
                "thumbnail": d.get("thumbnail"),
                "image_count": d.get("image_count"),
            }
        })

    index.upsert(vectors=vectors, namespace=namespace)
    return {
    "message": f"Upserted {len(vectors)} records.",
}



# Insert a new individual data
@app.post("/add_data")
def add_data(
    index_name: str, 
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
    images: List[str]=Query(...),
    namespace: str = "example-namespace"):
    
    index = pc.Index(index_name)
    
    new_data = [
        DataRecord(
            id=id,
            category_id=category_id,
            created_at=created_at,
            product_code=product_code,
            stock=stock,
            max_retail_price=max_retail_price,
            name=name,
            manufacturer_id=manufacturer_id,
            images=images,
            is_active=is_active,
            description=description,
            price=price,
            thumbnail=thumbnail,
            image_count=image_count
        )
    ]
    if len(new_data) == 0:
        return {"message": "No data provided"}

    texts = [d.description if d.description else d.name for d in new_data]
    dense_emb = pc.inference.embed(
        model="llama-text-embed-v2",
        inputs=texts,
        parameters={"input_type": "passage", "truncate": "END"}
    )

    sparse_emb = pc.inference.embed(
        model="pinecone-sparse-english-v0",
        inputs=texts,
        parameters={"input_type": "passage", "truncate": "END"}
    )

    vectors = []
    for d, de, se in zip(new_data, dense_emb, sparse_emb):
        vectors.append({
            "id": d.id,
            "values": de["values"],
            "sparse_values": {
                "indices": se["sparse_indices"],
                "values": se["sparse_values"]
            },
            "metadata": {
                "category_id": d.category_id,
                "created_at": d.created_at or "",
                "product_code": d.product_code,
                "stock": d.stock,
                "max_retail_price": d.max_retail_price,
                "name": d.name,
                "manufacturer_id": d.manufacturer_id,
                "images": ["".join(f'{i}:\'{url}\'' for i, url in enumerate(d.images or[]))],
                "is_active": d.is_active,
                "description": d.description,
                "price": d.price,
                "thumbnail": d.thumbnail,
                "image_count": d.image_count,
            }

        })

    index.upsert(vectors=vectors, namespace=namespace)
    
    return {"message": f"Inserted {len(vectors)} records into index '{index_name}'","Product_id":id}

# Update an existing data 
@app.put("/update_data")
def update_data(
    index_name: str,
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
    namespace: str = "example-namespace"):
    index = pc.Index(index_name)

    record = index.fetch(ids=[id], namespace=namespace)
    if not record.vectors:
        return {"error": f"ID '{id}' not found"}

    vec = record.vectors[id]
    old_metadata = vec.metadata
    old_values = vec.values
    old_sparse = vec.sparse_values
    new_metadata = dict(old_metadata)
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

    for key, value in updates.items():
        if value is not None:
            new_metadata[key] = value

    updated_vector = {
        "id": id,
        "values": old_values, 
        "sparse_values": old_sparse,
        "metadata": new_metadata
    }

    index.upsert(vectors=[updated_vector], namespace=namespace)

    return {
        "message": "Updated successfully",
        "updated_id": id,
        "updated_fields": {k: v for k, v in updates.items() if v is not None},
        "final_metadata": new_metadata
    }

#  delete data
@app.delete("/delete_data")
def delete_data(
    index_name: str,
    id: str,
    namespace: str = "example-namespace"):

    index = pc.Index(index_name)
    index.delete(ids=[id], namespace=namespace)
    return {"message": f"Record with ID '{id}' deleted successfully"}



# Hybrid search query
@app.post("/query")
def query(
    index_name: str,
    name: Optional[str] = None,
    # product_code: Optional[str] = None,
    description: Optional[str] = None,
    # price: Optional[int] = None,
    top_k: int = 5,
    namespace: str = "example-namespace",
    filter: Optional[Dict[str, Any]] = None,
    rerank: bool = False):
    index = pc.Index(index_name)

    if description:
        query=description
    elif name:
        query=name
    # elif product_code:
    #     query=product_code
    # elif price:
    #     query=str(price)


    dense = pc.inference.embed(
        model="llama-text-embed-v2",
        inputs=[query],
        parameters={"input_type": "passage", "truncate": "END"}
    )[0]

    sparse = pc.inference.embed(
        model="pinecone-sparse-english-v0",
        inputs=[query],
        parameters={"input_type": "passage", "truncate": "END"}
    )[0]

    q = {
        "top_k": top_k,
        "namespace": namespace,
        "vector": dense["values"],
        "sparse_vector": {
            "indices": sparse["sparse_indices"],
            "values": sparse["sparse_values"]
        },
        "include_metadata": True
    }

    if filter is not None and bool(filter):
        q["filter"] = filter

    if rerank:
        q["rerank"] = {
            "model": "bge-reranker-v2-m3",
            "top_n": top_k,
            "rank_by": "text"
        }

    result = index.query(**q)

    response = {
        "matches": [
            {
                "id": match.id,
                "score": match.score,
                "metadata": match.metadata
            }
            for match in result.matches
        ],
        "namespace": namespace,
        "top_k": top_k
    }

    return response

