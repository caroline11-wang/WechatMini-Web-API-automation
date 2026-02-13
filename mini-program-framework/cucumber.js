module.exports = {
  default: {
    requireModule: ["ts-node/register"],
    require: ["mini/features/steps/**/*.ts", "mini/tests/hooks.ts"],
    format: ["progress"],
  },
};
