import { z } from "zod";
export const projectSchema=z.object({
 id:z.number().optional(),title:z.string(),slug:z.string(),summary:z.string(),content:z.string(),status:z.string(),
 category:z.string(),featured:z.boolean(),published:z.boolean().optional(),thumbnail:z.string(),problem:z.string(),solution:z.string(),architecture:z.string(),
 features:z.array(z.string()),challenges:z.string(),learned:z.string(),stack:z.array(z.string()),github_url:z.string().nullable(),
 live_url:z.string().nullable(),start_date:z.string().nullable().optional(),end_date:z.string().nullable().optional(),order:z.number(),
 seo_title:z.string().optional(),seo_description:z.string().optional(),media:z.array(z.object({id:z.number().optional(),url:z.string(),kind:z.string(),alt:z.string(),poster_url:z.string().optional(),order:z.number()})).optional()
});
export const contentSchema=z.object({
 version:z.string(),contentRevision:z.number().int().nonnegative().default(0),updatedAt:z.string().optional(),hero:z.object({eyebrow:z.string(),statement:z.string(),roles:z.array(z.string()).min(1),headline:z.string().optional(),typewriter_lines:z.array(z.string()).optional(),marquee_items:z.array(z.string()).optional(),portrait_url:z.string().optional(),portrait_alt:z.string().optional(),portrait_variant:z.string().optional(),portrait_position:z.string().optional(),orbit_technologies:z.array(z.string()).optional()}),
 about:z.string(),projects:z.array(projectSchema),skill_groups:z.array(z.object({name:z.string(),skills:z.array(z.object({name:z.string(),level:z.string()}))})),
 experiences:z.array(z.object({company:z.string(),role:z.string(),type:z.string(),period:z.string(),bullets:z.array(z.string())})),
 socials:z.record(z.string(),z.string()),settings:z.record(z.string(),z.string())
});
export const cacheEnvelopeSchema=z.object({schemaVersion:z.literal(3),contentRevision:z.number().int().nonnegative(),savedAt:z.string(),data:contentSchema});
