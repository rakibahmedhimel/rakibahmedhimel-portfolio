import exported from "./exported-snapshot.json";
import type {Content} from "../types";
const raw=exported as unknown as Content;
export const snapshot:Content={...raw,contentRevision:raw.contentRevision??0};
