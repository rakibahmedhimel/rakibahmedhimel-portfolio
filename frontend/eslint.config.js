import js from "@eslint/js";
import tseslint from "typescript-eslint";

export default tseslint.config(
  {ignores:["dist/**","coverage/**","*.config.js","*.config.d.ts"]},
  js.configs.recommended,
  ...tseslint.configs.recommended,
  {
    files:["src/**/*.{ts,tsx}"],
    rules:{
      "@typescript-eslint/no-explicit-any":"off",
      "@typescript-eslint/no-unused-vars":["error",{"argsIgnorePattern":"^_"}],
      "@typescript-eslint/no-unused-expressions":"off",
      "no-empty":["error",{"allowEmptyCatch":true}]
    }
  },
  {
    files:["public/sw.js"],
    languageOptions:{globals:{self:"readonly",caches:"readonly",fetch:"readonly",URL:"readonly",Response:"readonly"}},
    rules:{"no-undef":"error"}
  }
);
