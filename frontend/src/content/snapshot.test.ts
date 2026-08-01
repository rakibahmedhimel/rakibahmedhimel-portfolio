import { describe,expect,it } from "vitest";
import { snapshot } from "./snapshot";
describe("public snapshot",()=>{it("has unique routes and honest external links",()=>{expect(new Set(snapshot.projects.map(p=>p.slug)).size).toBe(snapshot.projects.length);expect(snapshot.projects.every(p=>!p.live_url&&!p.github_url)).toBe(true)});it("contains core content without API",()=>{expect(snapshot.hero.statement.length).toBeGreaterThan(30);expect(snapshot.skill_groups.length).toBeGreaterThan(4)})});
