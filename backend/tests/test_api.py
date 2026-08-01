def project(slug="demo"):return {"title":"Demo system","slug":slug,"summary":"A valid project summary","status":"Draft","category":"Experiments","featured":False,"thumbnail":"","problem":"","solution":"","architecture":"","features":[],"challenges":"","learned":"","stack":[],"github_url":None,"live_url":None,"order":0,"content":"","seo_title":"","seo_description":""}
def test_health_and_public(client):
 assert client.get("/api/v1/health").status_code==200
 response=client.get("/api/v1/public/content");assert response.status_code==200
 assert response.headers["cache-control"]=="no-cache, must-revalidate"
 assert isinstance(response.json()["contentRevision"],int)
def test_auth_rejects_invalid(client):
 response=client.post("/api/v1/auth/login",json={"email":"admin@test.com","password":"wrong-pass"});assert response.status_code==401
 assert response.headers["cache-control"]=="no-store"
def test_admin_permissions(client):
 assert client.get("/api/v1/admin/projects").status_code in (401,403)
def test_crud_and_duplicate(client,auth):
 first=client.post("/api/v1/admin/projects",json=project(),headers=auth);assert first.status_code==201
 assert client.post("/api/v1/admin/projects",json=project(),headers=auth).status_code==409
 assert client.put(f"/api/v1/admin/projects/{first.json()['id']}",json={**project(),"title":"Changed"},headers=auth).status_code==200
 assert client.delete(f"/api/v1/admin/projects/{first.json()['id']}",headers=auth).status_code==204
def test_contact_validation(client):
 assert client.post("/api/v1/public/contact",json={"name":"A","email":"bad","message":"short"}).status_code==422
 assert client.post("/api/v1/public/contact",json={"name":"Rakib","email":"r@example.com","message":"A legitimate message body."}).status_code==201
def test_cms_publish_media_and_public_flow(client,auth):
 data={**project("cms-demo"),"published":True,"thumbnail":""}
 created=client.post("/api/v1/admin/projects",json=data,headers=auth);assert created.status_code==201
 uploaded=client.post("/api/v1/admin/media",headers=auth,files={"file":("thumb.png",b"small-image-payload","image/png")},data={"alt":"CMS thumbnail"})
 assert uploaded.status_code==201;url=uploaded.json()["url"]
 data.update({"title":"Persisted CMS title","summary":"Persisted public description","thumbnail":url})
 saved=client.put(f"/api/v1/admin/projects/{created.json()['id']}",json=data,headers=auth);assert saved.status_code==200
 gallery=client.post(f"/api/v1/admin/projects/{created.json()['id']}/media",json={"url":url,"kind":"image","alt":"Gallery image","poster_url":"","order":0},headers=auth)
 assert gallery.status_code==201
 public=client.get("/api/v1/public/content").json();item=next(x for x in public["projects"] if x["slug"]=="cms-demo")
 assert item["title"]=="Persisted CMS title" and item["thumbnail"]==url and len(item["media"])==1
 assert client.get(f"/api/v1/admin/projects/{created.json()['id']}/media",headers=auth).json()[0]["alt"]=="Gallery image"
def test_article_and_hero_publish_flow(client,auth):
 article={"title":"System design method","slug":"system-design-method","excerpt":"A useful article excerpt.","content":"<h2>Safe architecture</h2><script>bad()</script><p>Body text.</p>","cover_image":"/uploads/cover.png","inline_images":[],"category":"System Design","tags":["APIs"],"reading_time":5,"author":"Rakib Ahmed Himel","published":True,"featured":True,"seo_title":"","seo_description":"","og_image":"","order":0}
 created=client.post("/api/v1/admin/articles",json=article,headers=auth);assert created.status_code==201
 public=client.get("/api/v1/public/articles/system-design-method");assert public.status_code==200 and "<script>" not in public.json()["content"]
 hero={"content":{"eyebrow":"Updated hero","statement":"Updated statement","roles":["Backend Developer"],"typewriter_lines":["Persisted typewriter"],"marquee_items":["PERSISTED MARQUEE"]}}
 before=client.get("/api/v1/public/content").json()["contentRevision"]
 response=client.put("/api/v1/admin/sections/hero",json=hero,headers=auth);assert response.status_code==200 and response.headers["cache-control"]=="no-store"
 content=client.get("/api/v1/public/content").json();assert content["contentRevision"]>before
 live=content["hero"];assert live["typewriter_lines"]==["Persisted typewriter"] and live["marquee_items"]==["PERSISTED MARQUEE"]
