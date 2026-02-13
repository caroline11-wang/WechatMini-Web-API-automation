const {
	CucumberJSAllureFormatter,
	AllureRuntime,
} = require("allure-cucumberjs");

class AllureFormatter extends CucumberJSAllureFormatter {
	constructor(options) {
		const formatOptions = options?.parsedArgvOptions?.formatOptions ?? {};
		const resultsDir = formatOptions.resultsDir || "artifacts/allure";
		const allureRuntime = new AllureRuntime({ resultsDir });
		const config = {
			labels: formatOptions.labels || [],
			links: formatOptions.links || [],
			exceptionFormatter: formatOptions.exceptionFormatter,
		};
		super(options, allureRuntime, config);
	}
}

module.exports = AllureFormatter;
