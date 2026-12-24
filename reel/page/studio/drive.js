import { A as e, At as t, G as n, H as r, In as i, Jn as a, K as o, Ln as s, Mt as c, On as l, Pn as u, U as d, Un as f, _t as p, at as m, cr as h, d as g, fr as _, g as v, gt as y, h as b, j as x, k as S, kt as C, mt as w, n as T, or as E, ot as D, sr as O, vt as k } from "./skin.js";
import { n as A, r as j, t as M } from "./meshopt_decoder.module.js";
import { i as N, l as P, r as F, s as I, t as L, u as ee } from "./glsl.js";
import { facts as R, grab as te, through as ne } from "./grab.js";
// site3d/drive/places.js
var z = [
	.62,
	.62,
	.6
], B = [
	.6,
	.4,
	.05
], re = (e, t) => [
	Math.cos(.63 - e) * Math.cos(t),
	Math.sin(t),
	Math.sin(.63 - e) * Math.cos(t)
], V = (e) => ({
	sky: "dubai",
	skyTurn: e,
	sun: {
		dir: re(e, .333),
		color: [
			60,
			48,
			34
		]
	},
	sunShare: .7,
	skyMax: 40,
	ambient: [
		.24,
		.27,
		.33
	],
	sunOn: [
		1.12,
		.95,
		.72
	],
	night: 0,
	dim: .55,
	inside: 1.6,
	screens: .35,
	lamp: .3,
	head: 0,
	tail: .2,
	glow: 0,
	wet: 0,
	pulse: .4
}), ie = (e) => ({
	sky: "coast",
	skyTurn: e,
	sun: {
		dir: re(e, .106),
		color: [
			58,
			25,
			7.5
		]
	},
	sunShare: .42,
	skyMax: 40,
	ambient: [
		.42,
		.36,
		.36
	],
	sunOn: [
		1,
		.52,
		.18
	],
	night: .35,
	dim: .55,
	inside: 1.5,
	screens: .5,
	lamp: .5,
	head: .4,
	tail: .5,
	glow: 1,
	wet: 0,
	pulse: .4
}), ae = {
	city: {
		name: "City in the rain",
		room: [-4.9, 1.35],
		limit: 50,
		top: 23,
		above: {
			at: [
				-6.4,
				5.6,
				.6
			],
			to: [
				2.6,
				0,
				.2
			],
			fov: 62
		},
		where: "Station Road",
		out: 26,
		exposure: 1.5,
		inside: 2.1,
		env: 1.7,
		screens: 1,
		lamp: 1,
		speeds: [
			0,
			6,
			11,
			16
		],
		bend: 45e-5,
		hill: 0,
		bendAt: 260,
		fogA: [
			.06,
			.05,
			.048
		],
		fogB: [
			.01,
			.011,
			.018
		],
		fog: [
			.0062,
			6,
			.03
		],
		wet: 1,
		rain: 1,
		rainTint: [
			.62,
			.6,
			.6
		],
		tar: [
			.42,
			.42,
			.45
		],
		strip: {
			high: 13,
			left: 5,
			right: 17
		},
		lampRow: [
			8,
			32,
			16,
			0
		],
		lampAt: 1.4,
		lampTint: [
			9,
			6.2,
			3.6
		],
		sweep: [32, 16],
		lanes: [
			[
				2.32,
				.13,
				1,
				0,
				...z
			],
			[
				-1.9,
				.12,
				3,
				6,
				...z
			],
			[
				-5.95,
				.13,
				1,
				0,
				...B
			],
			[
				-8.05,
				.13,
				1,
				0,
				...B
			],
			[
				-11.3,
				.12,
				3,
				6,
				...z
			],
			[
				-14.3,
				.13,
				1,
				0,
				...z
			]
		],
		follow: {
			at: [
				-6.6,
				1.72,
				1.25
			],
			to: [
				1.7,
				.92,
				-.12
			],
			fov: 44
		},
		glow: 1,
		head: 1,
		sound: {
			rain: .9,
			city: .5
		},
		night: 1,
		ambient: [
			.42,
			.33,
			.26
		],
		lanesUsed: [
			[
				0,
				1,
				0,
				1,
				["rickshaw"],
				34
			],
			[
				-3.7,
				1,
				9,
				5,
				[
					"saloon",
					"rickshaw",
					"bus",
					"estate"
				]
			],
			[
				-9.7,
				-1,
				9,
				5,
				[
					"saloon",
					"estate",
					"rickshaw"
				]
			],
			[
				-12.9,
				-1,
				7.5,
				5,
				[
					"rickshaw",
					"lorry",
					"saloon",
					"bus"
				]
			]
		]
	},
	hills: {
		name: "Monsoon hills",
		room: [-4.25, .9],
		limit: 40,
		top: 20,
		where: "Ghat road",
		out: 21,
		sky: "hills",
		skyTurn: 0,
		exposure: .92,
		inside: 1.6,
		screens: .35,
		lamp: .3,
		speeds: [
			0,
			6,
			11,
			16
		],
		bend: .0021,
		hill: 22e-5,
		bendAt: 70,
		env: 1,
		fog: [
			.0074,
			10,
			.012
		],
		skyMax: 8,
		wet: .8,
		rain: .8,
		rainTint: [
			.62,
			.64,
			.66
		],
		tar: [
			.62,
			.62,
			.64
		],
		strip: {
			high: 10,
			left: 3.4,
			right: 7.6
		},
		ridge: {
			color: [
				.05,
				.075,
				.05
			],
			at: [
				.23,
				.52,
				.035,
				.86
			],
			turn: 1
		},
		wind: {
			fern: 2,
			bush: 1.5
		},
		lanes: [
			[
				1.86,
				.11,
				1,
				0,
				...z
			],
			[
				-1.75,
				.12,
				3,
				4.5,
				...z
			],
			[
				-5.32,
				.11,
				1,
				0,
				...z
			]
		],
		follow: {
			at: [
				-6.4,
				1.8,
				1.35
			],
			to: [
				1.9,
				.98,
				-.35
			],
			fov: 45
		},
		glow: 1,
		pulse: .3,
		head: .6,
		headPower: .18,
		tail: .5,
		sound: {
			rain: .8,
			wind: .4
		},
		night: .75,
		ambient: [
			.75,
			.78,
			.8
		],
		lanesUsed: [[
			0,
			1,
			0,
			1,
			["lorry"],
			62
		], [
			-3.55,
			-1,
			10,
			4,
			[
				"saloon",
				"lorry",
				"estate",
				"bus"
			]
		]]
	},
	coast: {
		name: "Coast at sunset",
		room: [-4.4, .95],
		limit: 60,
		top: 30,
		where: "Beach Road",
		out: 29,
		sky: "coast",
		skyTurn: 1.117,
		exposure: .82,
		inside: 1.5,
		screens: .5,
		lamp: .5,
		speeds: [
			0,
			7,
			13,
			19
		],
		bend: 5e-4,
		hill: 0,
		bendAt: 210,
		env: 1,
		fog: [
			.0016,
			20,
			.05
		],
		skyMax: 40,
		sun: {
			dir: [
				.878,
				.108,
				-.467
			],
			color: [
				58,
				25,
				7.5
			]
		},
		sunShare: .42,
		wet: 0,
		tar: [
			.95,
			.92,
			.9
		],
		strip: {
			high: 10,
			left: 6,
			right: 8.6
		},
		ridge: {
			color: [
				.055,
				.06,
				.085
			],
			at: [
				.03,
				.6,
				.012,
				.55
			],
			turn: 0
		},
		sea: {
			from: 23.5,
			to: 900,
			level: -2.02,
			foam: 1.6,
			deep: [
				.012,
				.04,
				.055
			]
		},
		wind: {
			coconut: 2.2,
			bush: 1.5
		},
		lanes: [
			[
				1.95,
				.11,
				1,
				0,
				...z
			],
			[
				-1.75,
				.12,
				3,
				4.5,
				...z
			],
			[
				-5.45,
				.11,
				1,
				0,
				...z
			]
		],
		follow: {
			at: [
				-6.5,
				1.55,
				1.5
			],
			to: [
				1.9,
				.95,
				-.55
			],
			fov: 45
		},
		glow: 1.2,
		pulse: .35,
		head: 1,
		headPower: .1,
		tail: .3,
		sound: {
			sea: .8,
			wind: .4
		},
		night: .5,
		ambient: [
			.5,
			.44,
			.42
		],
		sunOn: [
			1.5,
			.62,
			.2
		],
		lanesUsed: [[
			0,
			1,
			0,
			1,
			["rickshaw"],
			70
		], [
			-3.6,
			-1,
			11,
			4,
			[
				"saloon",
				"estate",
				"rickshaw",
				"bus"
			]
		]]
	},
	dubai: {
		name: "Dubai",
		dim: .55,
		side: {
			at: [
				.4,
				2.5,
				7.3
			],
			to: [
				.1,
				.62,
				0
			],
			fov: 35
		},
		room: [-.75, 12.3],
		limit: 100,
		top: 42,
		where: "Exit 47",
		out: 33,
		sky: "dubai",
		skyTurn: -2.6185,
		exposure: 1.4,
		inside: 1.6,
		screens: .35,
		lamp: .3,
		speeds: [
			0,
			11,
			20,
			28
		],
		bend: 16e-5,
		hill: 0,
		bendAt: 420,
		env: .5,
		fog: [
			.00125,
			40,
			.01
		],
		skyMax: 40,
		sun: {
			dir: [
				-.9388,
				.329,
				-.0987
			],
			color: [
				60,
				48,
				34
			]
		},
		sunShare: .72,
		wet: 0,
		tar: [
			1,
			.98,
			.95
		],
		strip: {
			high: 46,
			left: 50,
			right: 30
		},
		ridge: {
			color: [
				.16,
				.17,
				.19
			],
			at: [
				.1,
				.55,
				.01,
				.72
			],
			turn: 0,
			city: !0
		},
		wind: {
			date: 1.4,
			bush: 1
		},
		lanes: [
			[
				-1.75,
				.15,
				1,
				0,
				.62,
				.42,
				.04
			],
			[
				1.85,
				.15,
				3,
				9,
				...z
			],
			[
				5.5,
				.15,
				3,
				9,
				...z
			],
			[
				9.15,
				.15,
				3,
				9,
				...z
			],
			[
				13.4,
				.15,
				1,
				0,
				.62,
				.42,
				.04
			],
			[
				20.8,
				.15,
				1,
				0,
				.62,
				.42,
				.04
			],
			[
				24.6,
				.15,
				3,
				9,
				...z
			],
			[
				28.25,
				.15,
				3,
				9,
				...z
			],
			[
				31.9,
				.15,
				3,
				9,
				...z
			],
			[
				35.4,
				.15,
				1,
				0,
				.62,
				.42,
				.04
			]
		],
		follow: {
			at: [
				-6.7,
				1.5,
				-1.35
			],
			to: [
				2.2,
				1.12,
				.55
			],
			fov: 47
		},
		glow: 0,
		pulse: .35,
		head: 0,
		tail: .2,
		sound: { wind: .7 },
		night: 0,
		ambient: [
			.24,
			.27,
			.33
		],
		sunOn: [
			1.12,
			.95,
			.72
		],
		lanesUsed: [
			[
				0,
				1,
				0,
				1,
				["estate"],
				58
			],
			[
				3.65,
				1,
				22,
				5,
				[
					"saloon",
					"estate",
					"bus"
				]
			],
			[
				7.3,
				1,
				26,
				5,
				["saloon", "estate"]
			],
			[
				10.95,
				1,
				30,
				4,
				["saloon", "estate"]
			],
			[
				22.7,
				-1,
				28,
				5,
				["saloon", "estate"]
			],
			[
				26.4,
				-1,
				25,
				5,
				["saloon", "estate"]
			],
			[
				30.1,
				-1,
				22,
				5,
				[
					"saloon",
					"bus",
					"estate"
				]
			],
			[
				33.6,
				-1,
				19,
				4,
				[
					"lorry",
					"saloon",
					"bus"
				]
			]
		]
	},
	jln: {
		name: "JLN Marg",
		...V(-1.81),
		sheet: "jaipur",
		room: [-4.3, 4.3],
		limit: 60,
		top: 32,
		where: "JLN Marg",
		out: 31,
		exposure: 1.25,
		speeds: [
			0,
			8,
			14,
			20
		],
		bendAt: 260,
		env: .55,
		fog: [
			.0011,
			40,
			.01
		],
		tar: [
			1.35,
			1.32,
			1.28
		],
		strip: {
			high: 14,
			left: 6.5,
			right: 9,
			far: 13
		},
		ridge: {
			color: [
				.19,
				.165,
				.14
			],
			at: [
				.05,
				.6,
				.012,
				.74
			],
			turn: 1
		},
		wind: { bougain: 1.4 },
		lanes: [
			[
				5.12,
				.13,
				1,
				0,
				...z
			],
			[
				1.8,
				.13,
				3,
				6,
				...z
			],
			[
				-1.8,
				.13,
				3,
				6,
				...z
			],
			[
				-5.12,
				.13,
				1,
				0,
				...B
			],
			[
				-9.9,
				.13,
				1,
				0,
				...B
			],
			[
				-13.2,
				.13,
				3,
				6,
				...z
			],
			[
				-16.8,
				.13,
				3,
				6,
				...z
			],
			[
				-20.1,
				.13,
				1,
				0,
				...z
			]
		],
		follow: {
			at: [
				-6.6,
				1.62,
				1.2
			],
			to: [
				2.2,
				1.06,
				-.42
			],
			fov: 47
		},
		sound: {
			wind: .35,
			city: .3
		},
		lanesUsed: [
			[
				0,
				1,
				0,
				1,
				["saloon"],
				46
			],
			[
				3.6,
				1,
				10,
				4,
				[
					"rickshaw",
					"bus",
					"estate",
					"rickshaw"
				]
			],
			[
				-3.6,
				1,
				16,
				4,
				["saloon", "estate"]
			],
			[
				-11.4,
				-1,
				17,
				5,
				["saloon", "estate"]
			],
			[
				-15,
				-1,
				13,
				5,
				[
					"saloon",
					"bus",
					"estate"
				]
			],
			[
				-18.6,
				-1,
				9,
				4,
				[
					"rickshaw",
					"lorry",
					"saloon"
				]
			]
		]
	},
	pinkcity: {
		name: "Pink City bazaar",
		ground: [
			.55,
			.34,
			.24
		],
		...V(-2.02),
		sheet: "jaipur",
		room: [-4, 1.05],
		limit: 40,
		top: 26,
		where: "Hawa Mahal Road",
		out: 24,
		turns: [[
			352,
			402,
			.01,
			12
		], [
			470,
			520,
			-.01,
			12
		]],
		exposure: 1.25,
		speeds: [
			0,
			5,
			9,
			14
		],
		bendAt: 260,
		env: .55,
		fog: [
			.0014,
			30,
			.01
		],
		tar: [
			1.3,
			1.26,
			1.2
		],
		strip: {
			high: 13,
			left: 4.6,
			right: 16.2,
			far: 19
		},
		ridge: {
			color: [
				.19,
				.165,
				.14
			],
			at: [
				.05,
				.6,
				.012,
				.74
			],
			turn: 1
		},
		lanes: [
			[
				2.12,
				.12,
				1,
				0,
				...z
			],
			[
				-1.7,
				.12,
				2,
				4,
				...z
			],
			[
				-5.05,
				.12,
				1,
				0,
				...B
			],
			[
				-6.55,
				.12,
				1,
				0,
				...B
			],
			[
				-9.9,
				.12,
				2,
				4,
				...z
			],
			[
				-13.6,
				.12,
				1,
				0,
				...z
			]
		],
		follow: {
			at: [
				-6.5,
				1.66,
				-.9
			],
			to: [
				2.6,
				1.12,
				.18
			],
			fov: 48
		},
		sound: {
			wind: .15,
			city: .8
		},
		lanesUsed: [
			[
				0,
				1,
				0,
				1,
				["rickshaw"],
				38
			],
			[
				-3.4,
				1,
				7,
				5,
				[
					"rickshaw",
					"saloon",
					"rickshaw",
					"estate"
				]
			],
			[
				-8.2,
				-1,
				8,
				6,
				[
					"rickshaw",
					"saloon",
					"estate"
				]
			],
			[
				-11.8,
				-1,
				6,
				5,
				[
					"rickshaw",
					"lorry",
					"rickshaw",
					"saloon"
				]
			]
		]
	},
	amer: {
		name: "Amer Road, Jal Mahal",
		...ie(-2.12),
		sheet: "jaipur",
		room: [-4.2, 1.1],
		limit: 50,
		top: 30,
		where: "Amer Road",
		out: 28,
		turns: [[
			330,
			420,
			.0034,
			25
		], [
			560,
			650,
			-.0034,
			25
		]],
		exposure: .86,
		speeds: [
			0,
			6,
			12,
			18
		],
		bendAt: 260,
		env: 1,
		fog: [
			.0015,
			40,
			.03
		],
		tar: [
			1.2,
			1.16,
			1.1
		],
		strip: {
			high: 10,
			left: 5.2,
			right: 14,
			far: 18
		},
		ring: "amer",
		sea: {
			from: 12.4,
			to: 2600,
			level: -2.2,
			foam: 0,
			calm: .16,
			lake: 1,
			deep: [
				.02,
				.034,
				.034
			],
			banks: [
				.3,
				.22,
				.19,
				.1
			]
		},
		lanes: [
			[
				2.42,
				.13,
				1,
				0,
				...z
			],
			[
				-1.7,
				.13,
				3,
				6,
				...z
			],
			[
				-5.02,
				.13,
				1,
				0,
				...B
			],
			[
				-7.28,
				.13,
				1,
				0,
				...B
			],
			[
				-10.6,
				.13,
				3,
				6,
				...z
			],
			[
				-13.7,
				.13,
				1,
				0,
				...z
			]
		],
		follow: {
			at: [
				-6.6,
				1.66,
				-1
			],
			to: [
				2.3,
				1.12,
				-.1
			],
			fov: 48
		},
		sound: {
			wind: .5,
			city: .1
		},
		lanesUsed: [
			[
				0,
				1,
				0,
				1,
				["saloon"],
				46
			],
			[
				-3.4,
				1,
				13,
				4,
				[
					"saloon",
					"bus",
					"estate"
				]
			],
			[
				-8.9,
				-1,
				14,
				5,
				[
					"saloon",
					"estate",
					"rickshaw"
				]
			],
			[
				-12.3,
				-1,
				10,
				4,
				[
					"rickshaw",
					"lorry",
					"saloon"
				]
			]
		]
	},
	nahargarh: {
		name: "Nahargarh hill road",
		...ie(1.117),
		sheet: "jaipur",
		room: [-4, 1],
		limit: 30,
		top: 24,
		where: "Nahargarh Road",
		out: 22,
		exposure: .8,
		speeds: [
			0,
			5,
			9,
			14
		],
		bendAt: 200,
		wind_: 1,
		env: 1,
		fog: [
			.0016,
			30,
			.02
		],
		tar: [
			1.05,
			1,
			.95
		],
		strip: {
			high: 10,
			left: 3,
			right: 7.4,
			far: 16
		},
		ring: "nahargarh",
		lanes: [
			[
				1.98,
				.11,
				1,
				0,
				...z
			],
			[
				-1.75,
				.12,
				3,
				4.5,
				...z
			],
			[
				-5.3,
				.11,
				1,
				0,
				...z
			]
		],
		follow: {
			at: [
				-6.6,
				1.72,
				1
			],
			to: [
				2.3,
				1.04,
				-.3
			],
			fov: 48
		},
		sound: {
			wind: .7,
			birds: .5
		},
		lanesUsed: [[
			0,
			1,
			0,
			1,
			["saloon"],
			52
		], [
			-3.5,
			-1,
			8,
			4,
			[
				"saloon",
				"rickshaw",
				"estate"
			]
		]]
	},
	statue: {
		name: "Statue Circle, C-Scheme",
		sheet: "jaipur",
		room: [-7.8, 1.2],
		limit: 40,
		top: 26,
		where: "Statue Circle",
		out: 24,
		exposure: 1.35,
		inside: 2,
		env: 1.5,
		screens: 1,
		lamp: 1,
		speeds: [
			0,
			6,
			10,
			15
		],
		bendAt: 260,
		most: 2.6,
		turns: [
			[
				332,
				377,
				-.014,
				12
			],
			[
				377,
				523,
				.01042,
				15
			],
			[
				523,
				568,
				-.014,
				12
			]
		],
		ground: [
			.04,
			.034,
			.032
		],
		ridge: {
			color: [
				.04,
				.036,
				.05
			],
			at: [
				.05,
				.6,
				.008,
				.62
			],
			turn: 1,
			city: !0
		},
		fogA: [
			.2,
			.15,
			.16
		],
		fogB: [
			.026,
			.044,
			.105
		],
		fog: [
			.0032,
			20,
			.03
		],
		wet: 0,
		tar: [
			1.25,
			1.24,
			1.26
		],
		strip: {
			high: 13,
			left: 5,
			right: 11.4,
			far: 20
		},
		lampRow: [
			6.8,
			30,
			9,
			15
		],
		lampTint: [
			8,
			5.6,
			3.2
		],
		sweep: [30, 9],
		lampAt: 1.8,
		night: 1,
		ambient: [
			.34,
			.28,
			.24
		],
		glow: 1,
		head: 1,
		lanes: [
			[
				2.32,
				.13,
				1,
				0,
				...z
			],
			[
				-1.7,
				.12,
				3,
				6,
				...z
			],
			[
				-5.1,
				.12,
				3,
				6,
				...z
			],
			[
				-8.6,
				.13,
				1,
				0,
				...B
			]
		],
		follow: {
			at: [
				-6.6,
				1.68,
				1.1
			],
			to: [
				2.2,
				1.04,
				-.4
			],
			fov: 48
		},
		sound: {
			wind: .1,
			city: .5
		},
		lanesUsed: [
			[
				0,
				1,
				0,
				1,
				["saloon"],
				44
			],
			[
				-3.4,
				1,
				9,
				4,
				[
					"saloon",
					"rickshaw",
					"estate"
				]
			],
			[
				-6.8,
				1,
				12,
				4,
				["saloon", "estate"]
			]
		]
	},
	marine: {
		name: "Marine Drive, Mumbai",
		...ie(1.6),
		sheet: "india",
		ringPower: .8,
		room: [-7.9, 1.2],
		limit: 60,
		top: 32,
		where: "Marine Drive",
		out: 28,
		skyPower: .5,
		sun: {
			dir: re(1.6, .106),
			color: [
				20,
				8,
				2.6
			]
		},
		sunShare: .3,
		night: .8,
		inside: 1.9,
		screens: .9,
		lamp: 1,
		head: .9,
		tail: .8,
		glow: .9,
		ambient: [
			.34,
			.29,
			.28
		],
		sunOn: [
			.4,
			.22,
			.11
		],
		exposure: 1.02,
		speeds: [
			0,
			7,
			12,
			18
		],
		bendAt: 260,
		env: .9,
		fog: [
			9e-4,
			60,
			.02
		],
		tar: [
			1.15,
			1.1,
			1.05
		],
		strip: {
			high: 15,
			left: 4.4,
			right: 27,
			far: 31
		},
		ring: "marine",
		wind: { coconut: 2 },
		lampRow: [
			8.6,
			30,
			7,
			15
		],
		lampAt: 1.5,
		lampTint: [
			8,
			5.4,
			2.9
		],
		sweep: [30, 7],
		sea: {
			from: 13.4,
			to: 3e3,
			level: -2.5,
			foam: .5,
			calm: .8,
			rough: .34,
			deep: [
				.01,
				.02,
				.03
			]
		},
		lanes: [
			[
				2.42,
				.13,
				1,
				0,
				...z
			],
			[
				-1.72,
				.13,
				3,
				6,
				...z
			],
			[
				-5.2,
				.13,
				3,
				6,
				...z
			],
			[
				-8.6,
				.13,
				1,
				0,
				...B
			],
			[
				-10.9,
				.13,
				1,
				0,
				...B
			],
			[
				-14.3,
				.13,
				3,
				6,
				...z
			],
			[
				-17.8,
				.13,
				3,
				6,
				...z
			],
			[
				-21.3,
				.13,
				1,
				0,
				...z
			]
		],
		follow: {
			at: [
				-6.6,
				1.72,
				-1
			],
			to: [
				2.3,
				1.1,
				.12
			],
			fov: 48
		},
		sound: {
			sea: .5,
			city: .4,
			wind: .2
		},
		lanesUsed: [
			[
				0,
				1,
				0,
				1,
				["saloon"],
				46
			],
			[
				-3.45,
				1,
				13,
				4,
				[
					"saloon",
					"estate",
					"bus"
				]
			],
			[
				-6.9,
				1,
				17,
				4,
				["saloon", "estate"]
			],
			[
				-12.6,
				-1,
				17,
				5,
				["saloon", "estate"]
			],
			[
				-16.1,
				-1,
				13,
				5,
				[
					"saloon",
					"bus",
					"estate"
				]
			],
			[
				-19.6,
				-1,
				9,
				3,
				["saloon", "estate"]
			]
		]
	},
	kartavya: {
		name: "Kartavya Path, Delhi",
		...V(-2.02),
		sheet: "india",
		room: [-7.8, 1.2],
		limit: 50,
		top: 30,
		where: "Kartavya Path",
		out: 27,
		most: 2.6,
		turns: [
			[
				332,
				377,
				-.014,
				12
			],
			[
				377,
				523,
				.01042,
				15
			],
			[
				523,
				568,
				-.014,
				12
			]
		],
		exposure: 1.22,
		speeds: [
			0,
			6,
			11,
			16
		],
		bendAt: 260,
		env: .6,
		fog: [
			.0012,
			60,
			.01
		],
		tar: [
			1.35,
			1.32,
			1.28
		],
		strip: {
			high: 12,
			left: 4.6,
			right: 11,
			far: 16
		},
		ridge: {
			color: [
				.12,
				.145,
				.085
			],
			at: [
				.034,
				.7,
				.006,
				.7
			],
			turn: 1
		},
		lanes: [
			[
				2.32,
				.13,
				1,
				0,
				...z
			],
			[
				-1.7,
				.12,
				3,
				6,
				...z
			],
			[
				-5.1,
				.12,
				3,
				6,
				...z
			],
			[
				-8.6,
				.13,
				1,
				0,
				...z
			]
		],
		follow: {
			at: [
				-6.6,
				1.66,
				1.1
			],
			to: [
				2.3,
				1.1,
				-.4
			],
			fov: 48
		},
		sound: {
			wind: .3,
			birds: .4,
			city: .15
		},
		lanesUsed: [
			[
				0,
				1,
				0,
				1,
				["saloon"],
				50
			],
			[
				-3.4,
				1,
				11,
				3,
				["saloon", "estate"]
			],
			[
				-6.8,
				1,
				14,
				3,
				["saloon", "estate"]
			]
		]
	},
	ladakh: {
		name: "Ladakh mountain road",
		...V(3.07),
		sheet: "india",
		ringPower: .92,
		room: [-4, 1],
		limit: 40,
		top: 28,
		where: "Leh road",
		out: 23,
		exposure: 1.12,
		speeds: [
			0,
			6,
			11,
			16
		],
		bendAt: 240,
		env: .65,
		fog: [
			4e-4,
			80,
			.01
		],
		tar: [
			1.25,
			1.24,
			1.24
		],
		strip: {
			high: 10,
			left: 4,
			right: 7.4,
			far: 14
		},
		ring: "ladakh",
		wind: { poplar: 1.5 },
		lanes: [
			[
				1.98,
				.11,
				1,
				0,
				...z
			],
			[
				-1.75,
				.12,
				3,
				4.5,
				...B
			],
			[
				-5.3,
				.11,
				1,
				0,
				...z
			]
		],
		follow: {
			at: [
				-6.6,
				1.7,
				-.9
			],
			to: [
				2.3,
				1.14,
				.1
			],
			fov: 48
		},
		sound: { wind: .8 },
		lanesUsed: [[
			0,
			1,
			0,
			1,
			["estate"],
			58
		], [
			-3.5,
			-1,
			10,
			4,
			[
				"lorry",
				"saloon",
				"estate"
			]
		]]
	},
	rann: {
		name: "Rann of Kutch road",
		...ie(.4),
		sheet: "india",
		room: [-4, 1],
		limit: 80,
		top: 38,
		where: "White Rann",
		out: 26,
		exposure: .84,
		speeds: [
			0,
			9,
			17,
			24
		],
		bendAt: 320,
		env: 1,
		fog: [
			32e-5,
			160,
			.05
		],
		tar: [
			1.1,
			1.05,
			1
		],
		strip: {
			high: 7,
			left: 4.6,
			right: 8,
			far: 20
		},
		salt: {
			level: -1.25,
			to: 3e3,
			light: [
				.8,
				.66,
				.57
			],
			water: [.55, 1]
		},
		lanes: [
			[
				1.98,
				.11,
				1,
				0,
				...z
			],
			[
				-1.75,
				.12,
				3,
				4.5,
				...z
			],
			[
				-5.3,
				.11,
				1,
				0,
				...z
			]
		],
		follow: {
			at: [
				-6.6,
				1.66,
				1.2
			],
			to: [
				2.3,
				1.02,
				-.35
			],
			fov: 48
		},
		sound: { wind: .7 },
		lanesUsed: [[
			0,
			1,
			0,
			1,
			["estate"],
			70
		], [
			-3.5,
			-1,
			14,
			3,
			[
				"saloon",
				"lorry",
				"estate"
			]
		]]
	}
};
for (let e of Object.values(ae)) {
	let t = [...new Set(e.lanesUsed.filter((e) => e[1] > 0).map((e) => e[0]))].map((e) => ({ y: e })), n = e.lanesUsed.filter((e) => e[1] < 0).sort((e, t) => Math.abs(e[0]) - Math.abs(t[0]))[0];
	t.length < 2 && n && t.push({
		y: n[0],
		oncoming: !0
	}), e.mine = t.sort((e, t) => t.y - e.y);
}
function oe(e, t) {
	return {
		uGo: { value: 0 },
		uTime: { value: 0 },
		uWay: { value: P() },
		uMove: { value: new O(0, 1, 0) },
		uFogA: { value: new v(...e.fogA ?? [
			0,
			0,
			0
		]) },
		uFogB: { value: new v(...e.fogB ?? [
			0,
			0,
			0
		]) },
		uFog: { value: new h(...e.fog, e.skyMax ?? 60) },
		uSky: { value: t ?? null },
		uSkyTurn: { value: e.skyTurn ?? 0 },
		uSkyPower: { value: e.skyPower ?? 1 },
		uClip: { value: -99 },
		uSpeed: { value: 0 },
		uRun: { value: 0 },
		uTurned: { value: 0 },
		uBack: { value: -300 }
	};
}
var H = (e, t = {}) => ({
	...e ? { SKY: "" } : {},
	...t
});
async function U(e, { color: t = !1, repeat: n = !1, aniso: r = 4, mips: i = !0, flip: o = !0, tell: s, signal: c } = {}) {
	let d = await ne(new a(), e, s, c);
	return d.flipY = o, d.colorSpace = t ? u : "", d.wrapS = n ? l : b, d.wrapT = n === "both" ? l : b, d.anisotropy = r, d.generateMipmaps = i, d.minFilter = i ? D : m, d;
}
function se(e) {
	if (!e.folds) return null;
	let t = e.L, n = {};
	for (let r in e.folds) {
		let { at: i, x: a } = e.folds[r];
		n[r] = {
			to: Math.max(.9, i - .6),
			x: [
				a.at(-1) - t,
				...a,
				a[0] + t
			]
		};
	}
	return (r, i, a, o) => {
		let s = -i, c = s > e.road[1] ? s - e.road[1] : e.road[0] - s, l = c > .25 ? n[s > e.road[1] ? "left" : "right"] : null;
		if (!l) {
			a[o] = a[o + 1] = a[o + 2] = 0;
			return;
		}
		let u = (r % t + t) % t, d = l.x, f = 0, p = d.length - 1;
		for (; p - f > 1;) {
			let e = f + p >> 1;
			d[e] <= u ? f = e : p = e;
		}
		let m = Math.min(1, (c - .25) / (l.to - .25));
		a[o] = u - d[f], a[o + 1] = d[p] - u, a[o + 2] = m * m * (3 - 2 * m);
	};
}
var ce = (e, t, r) => {
	let i = se(t), a = r.length / 4, o = new Float32Array(a * 3);
	if (i) for (let e = 0; e < a; e++) i(r[e * 4], r[e * 4 + 2], o, e * 3);
	e.setAttribute("fold", new n(o, 3));
};
function W(e, t, n, r) {
	let i = new p(new f(900, 48, 24), new s({
		uniforms: {
			...e,
			...n ? {
				uRidge: { value: new v(...n.color) },
				uRidgeAt: { value: new h(...n.at) }
			} : {},
			...r ? {
				uRing: { value: r.tex },
				uRingAt: { value: new h(r.low, r.high, r.top, r.power ?? 1) },
				uTurned: e.uTurned
			} : {}
		},
		defines: H(t, n?.city ? { TOWERS: "" } : {}),
		side: 1,
		depthWrite: !1,
		depthTest: !1,
		vertexShader: "varying vec3 vP; varying float vFar; void main() { vP = position + cameraPosition; vFar = 0.; gl_Position = projectionMatrix * vec4(mat3(viewMatrix) * position, 1.); }",
		fragmentShader: L + (n ? I : "") + (r ? `${n ? "" : "uniform float uTurned;"} uniform sampler2D uRing; uniform vec4 uRingAt; vec4 soft(vec2 uv) { vec2 n = vec2(textureSize(uRing, 0)), p = uv * n - .5, i = floor(p), f = p - i, g = 1. - f, w0 = g * g * g / 6., w1 = (4. - 6. * f * f + 3. * f * f * f) / 6., w3 = f * f * f / 6., a = w0 + w1, b = 1. - a, h0 = (i + w1 / a - .5) / n, h1 = (i + 1.5 + w3 / b) / n; return mix(mix(textureLod(uRing, h1, 0.), textureLod(uRing, vec2(h0.x, h1.y), 0.), a.x), mix(textureLod(uRing, vec2(h1.x, h0.y), 0.), textureLod(uRing, h0, 0.), a.x), a.y); } vec3 ring(vec3 c, vec3 d) { float up = d.y / max(length(d.xz), .001), v = (up - uRingAt.x) / (uRingAt.y - uRingAt.x); if (v > 1.) return c; float a = atan(d.z, d.x) + uTurned; vec2 uv = vec2(fract(a * .15915494), clamp(v, .002, .998)); vec4 t = soft(uv); return mix(c, t.rgb * t.rgb * uRingAt.z * uRingAt.w, t.a); }` : "") + `void main() { vec3 d = normalize(vP - cameraPosition); vec3 c = skyAt(d, 0.); ${window.HOLES ? "if (d.y < -.012) { gl_FragColor = vec4(1., 0., 1., 1.); return; }" : ""} ${n ? "if (d.y < .5) c = ridges(c, d);" : ""} ${r ? "c = ring(c, d);" : ""} gl_FragColor = vec4(c, 1.);` + N + "}"
	}));
	return i.frustumCulled = !1, i.renderOrder = -20, i.layers.enable(2), i;
}
function le(e, t, n, i, a, o) {
	let c = (n) => {
		let [r, c] = n.split("~"), l = r % 10, u = r % 100 >= 10;
		return l === 1 ? G(e, t) : new s({
			...c ? {
				transparent: !0,
				depthWrite: !1
			} : {},
			...l === 3 ? { alphaToCoverage: !0 } : {},
			uniforms: {
				...e,
				uEdge: { value: a.L * 2 - 60 },
				uLake: { value: o ?? -99 },
				uAnchor: { value: a.anchor ?? 0 },
				uSheet: { value: i },
				uEmit: { value: a.emit * (a.glowKeep ?? .8) },
				uTop: { value: a.top },
				uFlicker: { value: 1 }
			},
			defines: H(t, {
				...l === 2 ? { GLASS: "" } : l === 3 ? { CUT: "" } : {},
				...u ? { ONCE: "" } : {},
				...c ? { FLIP: "" } : {},
				...+r >= 1e3 ? { RIGID: "" } : {}
			}),
			side: 2,
			vertexShader: `${F} attribute vec4 color; attribute vec3 fold; uniform float uLake, uTime, uAnchor; varying vec2 vUv; varying vec3 vL; varying vec3 vN; varying float vX, vUp; void main() { vUv = uv; vL = color.rgb; vec3 q0 = (modelMatrix * vec4(position, 1.)).xyz; vX = q0.x; vUp = q0.y;
#ifdef FLIP
  float dp = max(0., q0.y - uLake); q0.y = uLake - dp; q0.x += (sin(dp * 2.1 + uTime * 1.5 + q0.x * .21) + .6 * sin(dp * 5.3 - uTime * 2.3 + q0.x * .5)) * (.05 + .035 * dp);
#endif
#ifdef RIGID
  float ax = uAnchor; vec4 w = lineAt(ax); float cw = cos(w.w), sw = sin(w.w); vec3 p = vec3(w.x + (q0.x - ax) * cw - q0.z * sw, q0.y + w.z, w.y + q0.z * cw + (q0.x - ax) * sw + uMove.x); p = turned(p); heading = w.w;
#else
  vec3 p = folded(q0, fold);
#endif
  vN = facing(normal);
  vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; if (dot(vN, cameraPosition - p) < 0.) { vec4 b = projectionMatrix * vec4(q.xy, q.z - .04 - vFar * .002, 1.); gl_Position.z = b.z / b.w * gl_Position.w; } }`,
			fragmentShader: `${L} uniform sampler2D uSheet; uniform float uEmit, uTop, uClip, uEdge, uLake; varying vec2 vUv; varying vec3 vL, vN; varying float vX, vUp; void main() { if (vP.y < uClip) discard; vec4 t = texture2D(uSheet, vUv); float al = 1.;
#ifdef ONCE
  if (hash(gl_FragCoord.xy * .37) < smoothstep(uEdge * .82, uEdge, vX)) discard;
#endif
#ifdef CUT
  al = clamp((t.a - .5) / max(fwidth(t.a), .0001) + .5, 0., 1.); if (al < .06) discard; t.a = 1.;
#endif
#ifdef FLIP
  if (vUp < uLake) discard; vec3 W = normalize(cameraPosition - vP); al = mix(.30, .86, pow(1. - clamp(W.y, 0., 1.), 3.)); t.rgb *= vec3(.86, .92, .90);
#endif

#ifdef GLASS
  vec3 V = normalize(cameraPosition - vP), N = normalize(vN); if (dot(N, V) < 0.) N = -N; vec3 R = reflect(-V, N); float g = 1. - t.a, f = .16 + .84 * pow(1. - max(dot(N, V), 0.), 5.); vec3 c = t.rgb * vL * vL * uTop * mix(1., .55, g) + skyAt(normalize(vec3(R.x, max(R.y, -.05) * (1. + .02 * sin(vP.y * 1.7)), R.z)), 2.5) * g * f * 1.1;
#else
  vec3 c = t.rgb * vL * vL * uTop + t.rgb * (1. - t.a) * uEmit;
#endif
  gl_FragColor = vec4(air(c), al);` + N + "}"
		});
	}, l = {}, u = new r(), d = [];
	n.scene.updateMatrixWorld(!0);
	let f = [];
	n.scene.traverse((e) => {
		e.isMesh && f.push(e);
	});
	let m = se(a), h = new O();
	for (let e of f) {
		let t = e.geometry.attributes.position, n = new Float32Array(t.count * 3);
		if (m) for (let r = 0; r < t.count; r++) h.fromBufferAttribute(t, r).applyMatrix4(e.matrixWorld), m(h.x, h.z, n, r * 3);
		e.geometry.setAttribute("fold", new g(n, 3));
	}
	for (let e = 0; e < 3; e++) {
		let t = new r();
		for (let n of f) {
			let r = +n.material.name.slice(4) || 0, i = Math.floor(r / 10) % 10;
			if (!(i && i - 1 !== e)) for (let e of Math.floor(r / 100) % 10 && o !== void 0 ? [r + "", r + "~"] : [r + ""]) {
				let r = new p(n.geometry, l[e] ??= c(e));
				r.matrixAutoUpdate = !1, r.matrix.copy(n.matrixWorld), r.frustumCulled = !1, r.layers.enable(2), e.endsWith("~") && (r.renderOrder = -.5), t.add(r);
			}
		}
		u.add(t), d.push(t);
	}
	return {
		g: u,
		copies: d,
		move(t, n) {
			let r = a.L, i = n.getWorldDirection(new O()), o = e.uBack.value = i.x < -.35 ? -2 * r - 34 : -r - 34;
			d.forEach((e, s) => {
				let c = ((s * r - t - o) % (3 * r) + 3 * r) % (3 * r) + o;
				e.position.x = c;
				for (let e in l) +e.split("~")[0] >= 1e3 && Math.floor(parseInt(e) / 10) % 10 - 1 === s && (l[e].uniforms.uAnchor.value = a.anchor + c);
				e.visible = (i.x > -.35 || c < n.position.x + 12) && (i.x < .35 || c + r > n.position.x - 12);
			});
		}
	};
}
var G = (e, t) => new s({
	uniforms: e,
	defines: H(t),
	side: 2,
	transparent: !0,
	depthWrite: !1,
	vertexShader: `${F} varying vec2 vUv; void main() { vUv = uv; vec3 p = bent((modelMatrix * vec4(position, 1.)).xyz); vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }`,
	fragmentShader: `${L} uniform float uTime; varying vec2 vUv; void main() { vec2 a = fract(vUv * 1.); float y = vUv.y, t = uTime; float n = noise(vec2(vUv.x * 13., y * 7. + t * 2.3)) * .55 + noise(vec2(vUv.x * 34. + 7., y * 15. + t * 3.4)) * .45, edge = smoothstep(0., .22, vUv.x + (n - .5) * .25) * smoothstep(1., .78, vUv.x + (n - .5) * .25); float al = smoothstep(.22, .72, n) * edge * .92; vec3 c = skyAt(vec3(0., 1., 0.), 5.) * mix(.55, 1.05, n); gl_FragColor = vec4(air(c), al);` + N + "}"
});
function K(e, t, r, i) {
	let a = ue(), o = r.length * 3, c = new Float32Array(o * 4), l = new Float32Array(o * 2);
	for (let e = 0; e < 3; e++) r.forEach(([t, n, a, o, s], u) => {
		let d = e * r.length + u;
		c.set([
			t + e * i,
			a,
			-n,
			o
		], d * 4), l.set([s, u * .618 % 1], d * 2);
	});
	a.setAttribute("at", new n(c, 4)), a.setAttribute("way", new n(l, 2)), a.instanceCount = o;
	let u = new p(a, new s({
		uniforms: {
			...e,
			uLoop: { value: i * 3 },
			uFrom: e.uBack
		},
		defines: H(t),
		transparent: !0,
		depthWrite: !1,
		side: 2,
		vertexShader: `${F} ${de} attribute vec4 at; attribute vec2 way; varying vec2 vQ, vS; void main() { vec3 p = bent(vec3(rolled(at.x), at.yz)); vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); vQ = position.xy; vS = way; q.xy += position.xy * vec2(1., .42) * at.w; gl_Position = projectionMatrix * q; }`,
		fragmentShader: `${L} uniform float uTime; varying vec2 vQ, vS; void main() { float r = length(vQ); if (r > 1.) discard; vec2 p = vQ * vec2(2.2, 1.2) + vS.y * 40. + vec2(uTime * .025, 0.); float n = noise(p) * .6 + noise(p * 2.7 + uTime * .03) * .3 + noise(p * 6.) * .1, a = smoothstep(1., .15, r) * smoothstep(.22, .78, n) * vS.x * smoothstep(4., 22., vFar); vec3 d = normalize(vP - cameraPosition); gl_FragColor = vec4(skyAt(normalize(vec3(d.x, .05, d.z)), 4.) * 1.02, a);` + N + "}"
	}));
	return u.frustumCulled = !1, u.renderOrder = 4, u;
}
function q(e, t, n, r) {
	let i = new c(1, 1, 60, 40), a = i.attributes.position;
	for (let e = 0; e < a.count; e++) {
		let t = a.getX(e) * 2, r = a.getY(e) + .5;
		a.setXYZ(e, Math.sign(t) * t * t * 850 + 40, n.level, -(n.from + (n.to - n.from) * r * r));
	}
	i.computeBoundingSphere();
	let o = new p(i, new s({
		uniforms: {
			...e,
			uSunDir: { value: new O(...r.dir) },
			uSunColor: { value: new v(...r.color) },
			uDeep: { value: new v(...n.deep) },
			uBanks: { value: new h(...n.banks ?? [
				0,
				0,
				0,
				0
			]) },
			uShore: { value: new E(n.from, n.foam) },
			uCalm: { value: n.calm ?? 1 },
			uRough: { value: n.rough ?? 0 }
		},
		defines: H(t),
		depthWrite: !n.lake,
		side: 2,
		vertexShader: `${F} varying vec2 vW; void main() { vec3 q0 = position; vW = vec2(position.x, -position.z); q0.z += lineAt(q0.x).y + uMove.x; q0 = turned(q0); vP = q0; vec4 q = viewMatrix * vec4(q0, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }`,
		fragmentShader: `${L} uniform float uTime, uRun, uCalm, uRough; uniform vec3 uSunDir, uSunColor, uDeep; uniform vec4 uBanks; uniform vec2 uShore; varying vec2 vW;
vec3 wave(vec2 p, vec2 d, float f, float s, float t) { float a = dot(p, d) * f + t * s; float c = sin(a); return vec3(d * f * cos(a) * exp(c - 1.), exp(c - 1.)); }
void main() { vec2 w = vec2(vW.x + uRun, vW.y); float t = uTime, far = vFar; vec2 g = vec2(0.); float h = 0., a = .30, f = .22; vec2 d = normalize(vec2(.18, -1.)); for (int i = 0; i < 9; i++) { vec3 q = wave(w + g * .6, d, f, 1.05 * sqrt(f * 9.8) * .55, t); float k = smoothstep(2.6 / max(f, .01) * 32., 0., far); g += q.xy * a * mix(.35, 1., k); h += q.z * a; a *= .70; f *= 1.55; d = normalize(mat2(.76, -.65, .65, .76) * d + vec2(0., -.35)); }
  float small = noise(w * 2.1 + t * .7) - noise(w * 2.1 + vec2(.35, 0.) + t * .7), small2 = noise(w * 2.1 + t * .7 + 9.) - noise(w * 2.1 + vec2(0., .35) + t * .7 + 9.); g += vec2(small, small2) * .5 * smoothstep(160., 10., far); g *= uCalm;
  vec3 V = normalize(cameraPosition - vP), N = normalize(vec3(-g.x * .42, 1., g.y * .42)); N = normalize(mix(N, vec3(0., 1., 0.), smoothstep(60., 700., far) * .62)); float cv = max(dot(N, V), .02), fr = .02 + .98 * pow(1. - cv, 5.); vec3 R = reflect(-V, N); R.y = abs(R.y) + .015 + uRough * smoothstep(15., 260., far); R = normalize(R); vec3 up = skyAt(R, 3.) * (1. - uRough * .9); if (uBanks.w > 0.) up = mix(uBanks.rgb, up, smoothstep(uBanks.w * .45, uBanks.w * 1.5, R.y + .25 * uBanks.w * noise(R.xz * 5. / max(length(R.xz), .1)))); vec3 c = mix(uDeep * (1. + .8 * h), up, fr);
  float s = max(dot(R, uSunDir), 0.); c += uSunColor * (pow(s, 900.) * 1.6 + pow(s, 140.) * .10) * smoothstep(0., .2, fr + .1);
  float shore = vW.y - uShore.x, swash = uShore.y * (1.3 + .55 * sin(t * .55 + noise(vec2(w.x * .06, 1.)) * 6.) + .7 * noise(vec2(w.x * .21, t * .12))), line = smoothstep(1.2, 0., abs(shore - swash)) + smoothstep(1.6, 0., abs(shore - swash * 2.1 - 2.)) * .55 + smoothstep(2.2, 0., abs(shore - swash * 3.4 - 6.)) * .3, bub = noise(w * vec2(1.7, 3.4)) * .6 + noise(w * vec2(5., 7.) + t * .4) * .5; float foam = uShore.y > 0. ? clamp(line * smoothstep(.30, .78, bub + line * .22), 0., 1.) : 0.; c = mix(c, skyAt(vec3(0., 1., 0.), 6.) * 1.25 + uSunColor * .008, foam * .85); float al = smoothstep(swash - 1.1, swash + .4, shore); if (al < .01) discard;
  gl_FragColor = vec4(air(c), al);` + N + "}",
		transparent: !0
	}));
	return o.frustumCulled = !1, o.renderOrder = -1, o;
}
function J(e, t, n, r) {
	let i = new c(1, 1, 70, 70), a = i.attributes.position;
	for (let e = 0; e < a.count; e++) {
		let t = a.getX(e) * 2, r = a.getY(e) * 2;
		a.setXYZ(e, Math.sign(t) * Math.abs(t) ** 3 * n.to, n.level, -Math.sign(r) * Math.abs(r) ** 3 * n.to);
	}
	i.computeBoundingSphere();
	let o = new p(i, new s({
		uniforms: {
			...e,
			uSunDir: { value: new O(...r.dir) },
			uSunColor: { value: new v(...r.color) },
			uLight: { value: new v(...n.light) },
			uWater: { value: new O(...n.water) }
		},
		defines: H(t),
		side: 2,
		vertexShader: `${F} varying vec2 vW; void main() { vec3 q0 = position; vW = vec2(position.x, -position.z); q0.z += lineAt(clamp(q0.x, -300., 500.)).y + uMove.x; q0 = turned(q0); vP = q0; vec4 q = viewMatrix * vec4(q0, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }`,
		fragmentShader: `${L} uniform float uTime, uRun; uniform vec3 uSunDir, uSunColor, uLight, uWater; varying vec2 vW;
float plates(vec2 p, out float id) { vec2 b = floor(p), f = fract(p); float d1 = 9., d2 = 9.; id = 0.; for (int j = -1; j < 2; j++) for (int i = -1; i < 2; i++) { vec2 g = vec2(i, j), c = b + g, o = vec2(hash(c), hash(c + 17.3)) * .8 + .1; float d = length(g + o - f); if (d < d1) { d2 = d1; d1 = d; id = hash(c + 5.1); } else if (d < d2) d2 = d; } return d2 - d1; }
void main() { vec2 w = vec2(vW.x + uRun, vW.y); float far = vFar, near = smoothstep(75., 8., far), id, side = abs(vW.y + 1.6);
  float broad = noise(w * .013) * .55 + noise(w * .037 + 3.) * .30 + noise(w * .11 + 9.) * .15, water = smoothstep(uWater.x, uWater.x + .05, broad) * smoothstep(7., 12., side), damp_ = smoothstep(uWater.x - .16, uWater.x, broad);
  float e = plates(w * .62 + noise(w * 1.1) * .5, id), ridge_ = smoothstep(.16, .02, e) * near, fine = (noise(w * 9.) - .5) * near + (noise(w * 2.3) - .5) * smoothstep(160., 20., far);
  vec3 V = normalize(cameraPosition - vP); float grain = 1. + .20 * fine + .07 * (id - .5) * near + .26 * (broad - .5); vec3 c = uLight * vec3(.86, .85, .84) * grain; c *= mix(vec3(1.), vec3(.50, .44, .41), ridge_ * .72 * (1. - water)); c += uLight * .34 * smoothstep(.10, .03, abs(e - .15)) * near * (1. - water); c *= mix(vec3(1.), vec3(.74, .70, .69), damp_ * .75);
  vec2 g = vec2(noise(w * 1.7 + uTime * .5) - .5, noise(w * 1.7 - uTime * .4 + 7.) - .5) * .05 * smoothstep(90., 6., far); vec3 N = normalize(vec3(g.x, 1., g.y)), R = reflect(-V, N); R.y = abs(R.y) + .004; R = normalize(R); float cv = max(dot(N, V), 0.), fr = .03 + .97 * pow(1. - cv, 4.); vec3 mir = skyAt(R, 1.5); float s = max(dot(R, uSunDir), 0.); mir += uSunColor * (pow(s, 1600.) * 2. + pow(s, 200.) * .10);
  c = mix(c, mix(c * .55, mir, fr), water); vec3 Rs = normalize(vec3(R.x, max(R.y, .03), R.z)); c += (skyAt(Rs, 5.) * .30 + uSunColor * pow(s, 24.) * .012) * pow(1. - cv, 5.) * (1. - water) * uWater.y;
  gl_FragColor = vec4(air(c), 1.);` + N + "}"
	}));
	return o.frustumCulled = !1, o.renderOrder = -1, o;
}
var ue = () => {
	let e = new o();
	return e.setAttribute("position", new g(new Float32Array([
		-1,
		-1,
		0,
		1,
		-1,
		0,
		1,
		1,
		0,
		-1,
		1,
		0
	]), 3)), e.setIndex([
		0,
		1,
		2,
		0,
		2,
		3
	]), e;
}, de = "uniform float uGo, uLoop, uFrom; float rolled(float x) { float l = uLoop / 3., k = floor(x / l) * l; return mod(k - uGo - uFrom, uLoop) + uFrom + x - k; } /* a plant moves on together with the stretch of land it stands on, never before or after it */";
function et(e, t, r, i = 1) {
	let a = ue(), o = r.glow.length * 3, c = new Float32Array(o * 4), l = new Float32Array(o * 3), u = new Float32Array(o);
	for (let e = 0; e < 3; e++) r.glow.forEach((t, n) => {
		let i = e * r.glow.length + n;
		c.set([
			t[0] + e * r.L,
			t[2],
			-t[1],
			t[7] === void 0 || t[7] === e ? t[3] : 0
		], i * 4), l.set(t.slice(4, 7), i * 3), u[i] = t[8] ?? 1e4;
	});
	ce(a, r, c), a.setAttribute("rig", new n(u, 1)), a.setAttribute("at", new n(c, 4)), a.setAttribute("tint", new n(l, 3)), a.instanceCount = o;
	let d = new p(a, new s({
		uniforms: {
			...e,
			uLoop: { value: r.L * 3 },
			uFrom: e.uBack,
			uGain: { value: i }
		},
		defines: H(t),
		transparent: !0,
		depthWrite: !1,
		blending: 2,
		vertexShader: `${F} ${de} attribute vec4 at; attribute vec3 tint, fold; attribute float rig; varying vec2 vQ; varying vec3 vC; void main() { vec3 o = vec3(rolled(at.x), at.yz), p = rig > 5000. ? folded(o, fold) : stand(o, rig); vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); vC = tint; vQ = position.xy; float s = at.w * (1. + vFar * .010); q.xy += position.xy * s; q.z += min(.4, s * .4); gl_Position = projectionMatrix * q; }`,
		fragmentShader: `${L} uniform float uGain; varying vec2 vQ; varying vec3 vC; void main() { float r = length(vQ); if (r > 1.) discard; float a = exp(-r * r * 34.) * 2.2 + pow(1. - r, 3.) * .16; float f = exp(-pow(max(0., vFar - uFog.y) * uFog.x, 1.25) * .6); gl_FragColor = vec4(vC * a * uGain * f, 1.);` + N + "}"
	}));
	return d.frustumCulled = !1, d.renderOrder = 8, d.layers.enable(2), d;
}
function tt(e, t, n, r = -.09) {
	let i = new c(1, 1, 24, 24), a = i.attributes.position;
	for (let e = 0; e < a.count; e++) {
		let t = a.getX(e) * 2, n = a.getY(e) * 2;
		a.setXYZ(e, Math.sign(t) * Math.abs(t) ** 3 * 1100, r, -Math.sign(n) * Math.abs(n) ** 3 * 1100);
	}
	i.computeBoundingSphere();
	let o = new p(i, new s({
		uniforms: {
			...e,
			uEarth: { value: new v(...n) }
		},
		defines: H(t),
		side: 2,
		vertexShader: `${F} varying vec2 vW; void main() { vec3 q0 = turned(position); vW = position.xz; vP = q0; vec4 q = viewMatrix * vec4(q0, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }`,
		fragmentShader: `${L} uniform float uRun; uniform vec3 uEarth; varying vec2 vW; void main() { vec2 w = vec2(vW.x + uRun, vW.y); float n = noise(w * .08) * .6 + noise(w * .5) * .3 + noise(w * 2.7) * .1; gl_FragColor = vec4(air(uEarth * (.7 + .6 * n)), 1.);` + N + "}"
	}));
	return o.frustumCulled = !1, o.renderOrder = -1.5, o;
}
function nt(e, t, r, i, a, o, c, l) {
	let u = ue(), d = r.length, f = new Float32Array(d * 4), m = new Float32Array(d * 3), h = new Float32Array(d);
	r.forEach(([e, t, n, r, a, o = 1, s, c = 1e4], l) => {
		h[l] = c, f.set([
			e,
			n,
			-t,
			r
		], l * 4), m.set([
			i.turn === void 0 ? a : i.turn + (a - 3.14) * .07,
			o,
			l * .618 % 1
		], l * 3);
	}), ce(u, l, f), u.setAttribute("at", new n(f, 4)), u.setAttribute("way", new n(m, 3)), u.setAttribute("rig", new n(h, 1)), u.instanceCount = d;
	let g = new p(u, new s({
		uniforms: {
			...e,
			uLoop: { value: o },
			uFrom: e.uBack,
			uTree: { value: a },
			uSize: { value: new E(i.size, i.top) },
			uWind: { value: i.wind ?? 1 }
		},
		defines: H(t),
		side: 2,
		alphaToCoverage: !0,
		vertexShader: `${F} ${de} uniform vec2 uSize; uniform float uTime, uWind; attribute vec4 at; attribute vec3 way, fold; attribute float rig; varying vec2 vUv; varying vec3 vWay; void main() { vec3 base = vec3(rolled(at.x), at.yz); vec3 p = rig > 5000. ? folded(base, fold) : stand(base, rig); vec3 to = cameraPosition - p; float a = atan(-to.z, to.x) - way.x; vWay = vec3(a / .78539816, way.y, 0.); vec3 right = normalize(vec3(-to.z, 0., to.x)) * -1.; float s = uSize.x * at.w; vUv = position.xy * .5 + .5; float sway = sin(uTime * 1.3 + way.z * 40. + base.x * .1) * .012 * uWind * vUv.y * vUv.y * s; p += right * (position.x * s * .5 + sway); p.y += vUv.y * s; vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }`,
		fragmentShader: `${L} uniform sampler2D uTree; uniform vec2 uSize; uniform float uClip; varying vec2 vUv; varying vec3 vWay; vec4 view(float i) { i = mod(i, 8.); vec2 c = vec2(mod(i, 4.), floor(i / 4.)); vec2 uv = clamp(vUv, .004, .996); return texture2D(uTree, vec2((c.x + uv.x) / 4., 1. - (c.y + 1. - uv.y) / 2.)); } void main() { if (vP.y < uClip) discard; float i = floor(vWay.x), f = smoothstep(.3, .7, fract(vWay.x)); vec4 a = view(i), b = view(i + 1.), t = mix(a, b, f); float al = t.a; al = clamp((al - .42) / max(fwidth(al), .0001) + .5, 0., 1.); if (al < .06) discard; vec3 c = t.rgb * t.rgb * uSize.y * vWay.y; gl_FragColor = vec4(air(c), al);` + N + "}"
	}));
	return g.frustumCulled = !1, g.layers.enable(2), g;
}
function rt(e, t) {
	let n = document.createElement("canvas");
	n.width = 128, n.height = 16;
	let r = n.getContext("2d", { willReadFrequently: !0 });
	try {
		r.drawImage(e.image, 0, 0, 128, 16);
		let n = r.getImageData(0, 0, 128, 16).data, i = [];
		for (let e = 0; e < n.length; e += 4) i.push([
			n[e],
			n[e + 1],
			n[e + 2]
		].map((e) => (e / 255) ** 2 * t));
		i.sort((e, t) => t[1] - e[1]);
		let a = i.length / 10 | 0;
		return [
			0,
			1,
			2
		].map((e) => i.slice(0, a).reduce((t, n) => t + n[e], 0) / a);
	} catch {
		return [
			1,
			1,
			1
		];
	}
}
function it(e, t, n, r, i, a) {
	let [o, l] = r.road, u = l - o, d = new c(1, 1, 220, 4);
	{
		let e = d.attributes.position;
		for (let t = 0; t < e.count; t++) {
			let n = e.getX(t) + .5, r = n < .3 ? -240 * (1 - n / .3) ** 1.7 : 150 * (n - .3) + 1010 * (n - .3) * (n - .3);
			e.setXYZ(t, r, 0, -(o + (.5 + e.getY(t)) * u));
		}
		d.computeBoundingSphere();
	}
	let f = n.lanes, m = n.wet ?? 0, g = {
		...e,
		uL: { value: r.L },
		uTop: { value: r.top },
		uRoad: { value: i },
		uTar: { value: a.color },
		uTarN: { value: a.normal },
		uMirror: { value: null },
		uMirrorM: { value: new y() },
		uMirrorOn: { value: 0 },
		uWet: { value: m },
		uRain: { value: n.rain ?? 0 },
		uShade: { value: null },
		uShadeM: { value: new y() },
		uDark: { value: new O(...rt(i, r.top).map((e, t) => e * (n.ambient && n.sunOn ? 1.3 * n.ambient[t] / (n.ambient[t] + n.sunOn[t]) : (1 - (n.sunShare ?? 0)) * [
			.93,
			1,
			1.09
		][t])).map((e, t, n) => e * .55 + (n[0] * .25 + n[1] * .65 + n[2] * .1) * .45)) },
		uSun: { value: new h(...n.sun?.dir ?? [
			0,
			1,
			0
		], n.sunShare ?? 0) },
		uTone: { value: new v(...n.tar ?? [
			1,
			1,
			1
		]) },
		uHead: { value: 0 },
		uTail: { value: 0 },
		uBrake: { value: 1 }
	}, _ = f.map(([e, t, n, r, i, a, o]) => `{ float e = fwidth(q.y) * .7 + .004, a = smoothstep(${(t / 2).toFixed(3)} + e, ${(t / 2).toFixed(3)} - e, abs(q.y - (${(-e).toFixed(3)})));${r ? ` float t = mod(q.x, ${(n + r).toFixed(2)}), ex = fwidth(q.x) + .01; a *= smoothstep(-ex, ex, t) * smoothstep(${n.toFixed(2)} + ex, ${n.toFixed(2)} - ex, t);` : ""} mark = mix(mark, vec4(${i.toFixed(3)}, ${a.toFixed(3)}, ${o.toFixed(3)}, 1.), a * wear); }`).join("\n"), b = new p(d, new s({
		uniforms: g,
		defines: H(t, n.sun ? { SUN: "" } : {}),
		extensions: {},
		vertexShader: `${F} varying vec2 vAt; void main() { vAt = position.xz; vec3 p = bent(position); vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }`,
		fragmentShader: `${L} varying vec2 vAt; uniform float uGo, uL, uTop, uTime, uMirrorOn, uWet, uRain, uSpeed, uHead, uTail, uBrake; uniform vec4 uSun; uniform vec3 uTone, uDark; uniform sampler2D uRoad, uTar, uTarN, uMirror, uShade; uniform mat4 uMirrorM, uShadeM;
vec2 ripple(vec2 p, float t) { vec2 c = floor(p), n = vec2(0.); for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++) { vec2 g = c + vec2(i, j); float h = hash(g), k = fract(t + h); vec2 d = p - g - vec2(hash(g + 7.1), hash(g + 3.7)); float r = length(d), w = sin((r - k * 1.1) * 26.) * exp(-abs(r - k * 1.1) * 9.) * (1. - k) * step(r, 1.2); n += d / max(r, .02) * w; } return n; }
void main() {
  float flat_ = vAt.y, own = vP.z; vec2 q = vec2(vAt.x + uGo, flat_); vec3 V = normalize(cameraPosition - vP);
  vec3 tar = texture2D(uTar, q / 3.2).rgb, big = texture2D(uTar, q.yx / 17. + .37).rgb; float patchy = noise(q * vec2(.11, .5)); tar = tar * mix(.72, 1.18, big.r * 2.2) * mix(.88, 1.08, patchy) * uTone;
  float track = (abs(mod(flat_ + 1.75 + 35., 3.5) - 1.75) - .78) / .30; track = exp(-track * track); tar *= 1. - .10 * track;                                      // darker where tyres run
  vec4 mark = vec4(0.); float wear = .55 + .45 * smoothstep(.16, .42, texture2D(uTar, q / 1.7).g + patchy * .16);
  ${_}
  vec3 base = mix(tar, mark.rgb, mark.a * .9), l = texture2D(uRoad, vec2(fract(q.x / uL), (${(-o).toFixed(3)} - flat_) / ${u.toFixed(3)})).rgb; l = l * l * uTop;
#ifdef SUN
  { vec4 s = uShadeM * vec4(vP, 1.); vec3 c = s.xyz / s.w * .5 + .5; float lit = 1.; if (c.x > 0. && c.x < 1. && c.y > 0. && c.y < 1.) { float zb = 0., nb = 0.; for (int i = 0; i < 4; i++) { float z = texture2D(uShade, c.xy + vec2(i < 2 ? -.003 : .003, i % 2 == 0 ? -.003 : .003)).r, k = step(z, c.z - .0022); zb += z * k; nb += k; } float r = .0005 + .0007 * (nb > 0. ? (c.z - zb / nb) * 29. : 0.); // softer the further the shadow falls
    lit = 0.; for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++) lit += step(c.z - .0022, texture2D(uShade, c.xy + vec2(i, j) * r).r); lit /= 9.; } l = mix(min(l, uDark), l, lit); l = max(l, uDark * .78); /* the open sky reaches into every shadow */ }
#endif
  if (uHead > 0.) { float d = vP.x - 2.2, near = smoothstep(.1, 3., d); vec2 z = (vec2(own) + vec2(.62, -.62)) / (.45 + .135 * max(d, 0.)); l += uHead * vec3(1., .97, .90) * near * (exp(-z.x * z.x) + exp(-z.y * z.y)) * 26. / (26. + d * d) * smoothstep(75., 25., d); }
  if (uTail > 0.) { float d = clamp(-2.25 - vP.x, 0., 30.); l += uTail * vec3(1., .05, .03) * smoothstep(0., .5, d) * exp(-d * .55) * exp(-own * own * .5) * .42 * uBrake; }
  float pool = smoothstep(.40, .66, noise(q * vec2(.13, .55)) * .62 + noise(q * vec2(.6, 1.7)) * .38 + track * .07), wet = uWet * mix(.45, 1., pool); vec3 n2 = texture2D(uTarN, q / 3.2).xyz * 2. - 1.; vec2 bump = n2.xy * mix(1., .10, pool * uWet) * mix(.35, .16, uWet); if (uRain > 0. && vFar < 40.) bump += ripple(q * 5.5, uTime * 1.6) * uRain * .10 * smoothstep(40., 8., vFar) * mix(.35, 1., pool);
  base *= mix(1., .46, wet); vec3 c = base * l;
  float cosV = max(V.y, .001), fres = .02 + .98 * pow(1. - cosV, 5.); vec3 R = reflect(-V, normalize(vec3(bump.x * .5, 1., bump.y * .5)));
  vec3 refl; float lod = mix(4.2, .6, pool * uWet);
  if (uMirrorOn > 0.) { vec4 s = uMirrorM * vec4(vP.x, 0., vP.z, 1.); vec2 uv = s.xy / s.w * .5 + .5; float reach = mix(.055, .012, pool) * (.35 + 5. / (vFar + 4.)); uv += bump * vec2(.05, .12) * (.3 + 3. / (vFar + 3.)); refl = vec3(0.); float k = 0.; for (int i = -3; i <= 3; i++) { float f = float(i) / 3., wg = exp(-f * f * 1.6); refl += textureLod(uMirror, clamp(uv + vec2(0., f * reach), .002, .998), lod).rgb * wg; k += wg; } refl /= k; }
  else { refl = min(skyAt(vec3(R.x, abs(R.y), R.z), 5.), vec3(1.6)) * mix(1., .42, uWet); refl *= mix(clamp(dot(l, vec3(.5)), .25, 1.), 1., uWet); }
  c += refl * fres * mix(.10, 1., wet) * mix(1., 1.6, uWet);
  gl_FragColor = vec4(air(c), 1.);` + N + "}"
	}));
	return b.frustumCulled = !1, b.renderOrder = -2, {
		m: b,
		u: g
	};
}
function at(e, t, r) {
	let i = Math.round((r ? 1500 : 4200) * (t.rain ?? 0)), a = ue(), o = new Float32Array(i * 4);
	for (let e = 0; e < o.length; e++) o[e] = Math.random();
	a.setAttribute("at", new n(o, 4)), a.instanceCount = i;
	let c = new p(a, new s({
		uniforms: {
			...e,
			uTint: { value: new v(...t.rainTint ?? [
				.5,
				.52,
				.58
			]) },
			uInside: { value: 0 }
		},
		transparent: !0,
		side: 2,
		depthWrite: !1,
		blending: 1,
		vertexShader: "uniform float uTime, uSpeed, uGo, uInside; attribute vec4 at; varying float vA; varying vec2 vQ; void main() { vec3 box = vec3(26., 9., 18.), v = vec3(-uSpeed, -8.6 - at.w * 1.8, .7); vec3 o = cameraPosition + vec3(4., 0., 0.); vec3 p = at.xyz * box + v * vec3(0., uTime, uTime) - vec3(uGo, 0., 0.); p = mod(p - o + box * .5, box) + o - box * .5; vec3 dir = normalize(v); vec4 a = viewMatrix * vec4(p, 1.), b = viewMatrix * vec4(p - v * .020, 1.); vec2 s = normalize((b.xy / -b.z - a.xy / -a.z) + 1e-5); vec2 side = vec2(-s.y, s.x); vec4 q = mix(a, b, position.y * .5 + .5); q.xy += side * position.x * (.0022 + .0007 * -q.z); vA = smoothstep(.6, 2.2, -a.z) * smoothstep(13., 6., -a.z) * step(.05, p.y); vec3 c = abs(p - vec3(-.1, .75, 0.)); if (c.x < 2.4 && c.y < .85 && c.z < .95) vA = 0.; if (uInside > .5 && length(p - cameraPosition) < 2.) vA = 0.; vQ = position.xy; gl_Position = projectionMatrix * q; }",
		fragmentShader: "uniform vec3 uTint; varying float vA; varying vec2 vQ; float hash(vec2 p) { return fract(sin(dot(p, vec2(12.9, 78.2))) * 43758.5); } void main() { float a = (1. - vQ.x * vQ.x) * (1. - vQ.y * vQ.y * .8) * vA; if (a < .01) discard; gl_FragColor = vec4(uTint, a * .55);" + N + "}"
	}));
	return c.frustumCulled = !1, c.renderOrder = 9, c;
}
function ot(e, t) {
	let r = ue(), i = /* @__PURE__ */ new Float32Array(360);
	for (let e = 0; e < 90; e++) i.set([
		Math.random(),
		e % 4,
		Math.random(),
		Math.random()
	], e * 4);
	r.setAttribute("at", new n(i, 4)), r.instanceCount = 90;
	let a = new p(r, new s({
		uniforms: {
			...e,
			uTint: { value: new v(...t.rainTint ?? [
				.5,
				.52,
				.58
			]) }
		},
		transparent: !0,
		depthWrite: !1,
		vertexShader: "uniform float uTime, uSpeed; attribute vec4 at; varying vec2 vQ; varying float vA; void main() { float k = fract(at.x + uTime * (.9 + at.w * .5)), sp = uSpeed; float front = step(at.y, 1.5), side = mod(at.y, 2.) * 2. - 1.; vec3 p = vec3(mix(-1.55, 1.05, front) - k * (.5 + sp * .085) * mix(1., .55, front), .10 + k * (.10 + sp * .022) * (.6 + at.z * .8), side * (.80 + k * .28 * at.z)); vec4 q = viewMatrix * vec4(p, 1.); float s = .10 + k * (.22 + sp * .016); q.xy += position.xy * s; vQ = position.xy; vA = (1. - k) * smoothstep(0., .12, k) * smoothstep(4., 18., sp) * .075 * mix(1., .5, front); gl_Position = projectionMatrix * q; }",
		fragmentShader: "uniform vec3 uTint; varying vec2 vQ; varying float vA; float hash(vec2 p) { return fract(sin(dot(p, vec2(12.9, 78.2))) * 43758.5); } void main() { float r = dot(vQ, vQ); if (r > 1.) discard; gl_FragColor = vec4(uTint, (1. - r) * (1. - r) * vA * (.55 + .45 * hash(floor(vQ * 9.) + vA)));" + N + "}"
	}));
	return a.frustumCulled = !1, a.renderOrder = 7, a;
}
function st(e, n, r, i) {
	let a = new _(4, 4, {
		type: d,
		minFilter: D,
		magFilter: m,
		generateMipmaps: !0
	}), o = new t(), s = new y();
	new y(), o.layers.set(2);
	let c = new O(), l = new O(), u = new O(), f = new E();
	return {
		rt: a,
		cam: o,
		M: s,
		scale: i ? .38 : .5,
		render(t) {
			e.getDrawingBufferSize(f);
			let i = Math.max(64, Math.round(f.x * this.scale)), d = Math.max(64, Math.round(f.y * this.scale));
			(a.width !== i || a.height !== d) && a.setSize(i, d), t.updateMatrixWorld(), c.setFromMatrixPosition(t.matrixWorld), l.set(0, 0, -1).transformDirection(t.matrixWorld), u.set(0, 1, 0).transformDirection(t.matrixWorld), c.y = -c.y, l.y = -l.y, u.y = -u.y, o.position.copy(c), o.up.copy(u), o.lookAt(l.add(c)), o.near = t.near, o.far = t.far, o.updateMatrixWorld(), o.projectionMatrix.copy(t.projectionMatrix), o.projectionMatrixInverse.copy(t.projectionMatrixInverse), s.copy(o.projectionMatrix).multiply(o.matrixWorldInverse);
			let p = e.toneMapping, m = n.background;
			e.toneMapping = 0, n.background = null, r.uClip.value = -.02, e.setRenderTarget(a), e.clear(), e.render(n, o), e.setRenderTarget(null), r.uClip.value = -99, e.toneMapping = p, n.background = m;
		},
		close() {
			a.dispose();
		}
	};
}
function ct(e, t, n, r) {
	let i = new _(1024, 1024, { depthTexture: new S(1024, 1024) }), a = new C(-4, 4, 2.6, -2.6, 1, 30), o = new O(...n), s = r.map((e) => e.visible), c = t.background;
	a.position.copy(o).multiplyScalar(14), a.lookAt(0, .4, 0), a.updateMatrixWorld();
	for (let e of r) e.visible = !1;
	return t.background = null, t.overrideMaterial = new k({ side: 2 }), e.setRenderTarget(i), e.clear(), e.render(t, a), e.setRenderTarget(null), t.overrideMaterial.dispose(), t.overrideMaterial = null, t.background = c, r.forEach((e, t) => {
		e.visible = s[t];
	}), {
		rt: i,
		m: new y().multiplyMatrices(a.projectionMatrix, a.matrixWorldInverse)
	};
}
function lt(e, t, n, r, i, a, o, s = 60) {
	let c = i.L, u = new _(2048, 256, {
		type: d,
		minFilter: D,
		magFilter: m,
		generateMipmaps: !0,
		wrapS: l
	}), f = new C(-c / 2, c / 2, a, 0, .1, s), p = e.toneMapping, h = t.background, g = r.uFog.value.x, y = n.sky.visible, b = e.getClearAlpha(), x = e.getClearColor(new v());
	f.layers.set(2), e.toneMapping = 0, t.background = null, r.uFog.value.x = 0, n.sky.visible = !1, r.uGo.value = 0;
	let S = n.walls.copies.map((e) => [e.position.x, e.visible]);
	n.walls.copies.forEach((e, t) => {
		e.position.x = (t - 1) * c, e.visible = !0;
	});
	for (let e of o) e.visible = !1;
	e.setClearColor(0, 0), e.setRenderTarget(u), e.clear(), e.autoClear = !1;
	for (let [n, r] of [[-1, 0], [1, 128]]) f.position.set(c / 2, 0, 0), f.lookAt(c / 2, 0, n * 10), f.updateMatrixWorld(), u.viewport.set(0, r, 2048, 128), u.scissor.set(0, r, 2048, 128), u.scissorTest = !0, e.setRenderTarget(u), e.render(t, f);
	e.setRenderTarget(null), e.autoClear = !0, u.scissorTest = !1, u.viewport.set(0, 0, 2048, 256), e.setClearColor(x, b), e.toneMapping = p, t.background = h, r.uFog.value.x = g, n.sky.visible = y;
	for (let e of o) e.visible = !0;
	return n.walls.copies.forEach((e, t) => {
		[e.position.x, e.visible] = S[t];
	}), u;
}
function ut(e, n, r, i, a) {
	let o = new _(a ? 448 : 896, a ? 160 : 320, {
		type: d,
		minFilter: m,
		magFilter: m,
		samples: a ? 0 : 4
	}), s = new t(36, 2.8, .1, 1200), c = new y();
	return s.layers.enable(2), s.position.set(-2.5, 1.12, 0), s.lookAt(-30, .75, 0), s.updateMatrixWorld(), c.copy(s.projectionMatrix).multiply(s.matrixWorldInverse), {
		rt: o,
		M: c,
		render(t, r) {
			let a = e.toneMapping, c = n.background, l = t.map((e) => e.visible), u = r.uMirrorOn.value, d = i.walls.copies.map((e) => e.visible);
			t.forEach((e) => {
				e.visible = !1;
			}), r.uMirrorOn.value = 0, i.walls.copies.forEach((e) => {
				e.visible = e.position.x < 0;
			}), e.toneMapping = 0, n.background = null, e.setRenderTarget(o), e.clear(), e.render(n, s), e.setRenderTarget(null), e.toneMapping = a, n.background = c, r.uMirrorOn.value = u, t.forEach((e, t) => {
				e.visible = l[t];
			}), i.walls.copies.forEach((e, t) => {
				e.visible = d[t];
			});
		},
		close() {
			o.dispose();
		}
	};
}
function dt(e, t, n) {
	let r = (e) => {
		let t = e.axis, n = new O(0, 0, -1).addScaledVector(t, t.z).normalize();
		return [
			e.node.position,
			n,
			new O().crossVectors(t, n)
		];
	}, [i, a, o] = r(n.Wiper1), [c, l, u] = r(n.Wiper2), d = new p(t.geometry, new s({
		uniforms: {
			...e,
			uWipe: { value: 0 },
			p1: { value: i },
			a1: { value: a },
			b1: { value: o },
			p2: { value: c },
			a2: { value: l },
			b2: { value: u },
			uWorld: { value: null }
		},
		transparent: !0,
		depthWrite: !1,
		side: 2,
		vertexShader: "varying vec3 vG; varying vec3 vP; varying float vFar; varying vec4 vS; void main() { vec4 w = modelMatrix * vec4(position, 1.); vG = vP = w.xyz; vec4 q = viewMatrix * w; vFar = 1.; gl_Position = vS = projectionMatrix * q; }",
		fragmentShader: `${L} uniform float uWipe; uniform sampler2D uWorld; varying vec4 vS; uniform vec3 p1, a1, b1, p2, a2, b2; varying vec3 vG;
      float dry(vec3 p, vec3 a, vec3 b, float r0, float r1, float reach) { vec3 d = vG - p; float x = dot(d, a), y = dot(d, b), r = length(vec2(x, y)), f = atan(y, x) / reach; if (r < r0 || r > r1 || f < 0. || f > 1.) return 9.; float w = acos(1. - 2. * f) * .15915494; float s1 = uWipe - w, s2 = uWipe - 1. + w; s1 = s1 < 0. ? s1 + 1. : s1; s2 = s2 < 0. ? s2 + 1. : s2; return min(s1, s2); }
      vec4 layer(vec2 q, float size, float since, float seed) { vec2 g = q / size, c = floor(g); float h = hash(c + seed), k = hash(c * 1.7 + seed + 3.), born = h * 1.4; if (since < born * .9 || k < .55) return vec4(0.); vec2 o = vec2(hash(c + 7. + seed), hash(c + 13. + seed)) * .5 - .25, d = g - c - .5 - o; float r = mix(.12, .34, k * k), l = length(d * vec2(1., .82)) / r; if (l > 1.) return vec4(0.); return vec4(d / r, l, 1.); }
      void main() { float since = min(dry(p1, a1, b1, .10, .605, 1.5), dry(p2, a2, b2, .10, .505, 1.4)); vec2 q = vec2(vG.z, vG.y * 1.75); vec4 d = layer(q, .0105, since, 0.); if (d.w == 0.) d = layer(q + .37, .0056, since, 5.); if (d.w == 0.) d = layer(q + .11, .021, since * .55, 9.); if (d.w == 0.) { float film = smoothstep(.07, .0, since) * .16; if (film < .004) discard; gl_FragColor = vec4(textureLod(uWorld, vec2(vS.x / vS.w * .5 + .5, .3), 6.).rgb, film); } else { float z = sqrt(max(0., 1. - d.z * d.z)); vec2 o = d.xy * vec2(-.30, .34) * (1.1 - .5 * z); vec3 c = textureLod(uWorld, clamp(vec2(vS.x / vS.w * .5 + .5, .47) + o, .01, .99), 3.4).rgb, up = textureLod(uWorld, vec2(vS.x / vS.w * .5 + .5, .25), 7.).rgb; c = mix(c, up * .55, smoothstep(.05, .75, d.y)) * mix(.62, 1.12, z); c += up * smoothstep(.26, .06, length(d.xy - vec2(-.28, .40))) * .8; gl_FragColor = vec4(c, smoothstep(1., .70, d.z) * .78); } ` + N + "}"
	}));
	return d.renderOrder = 6, d.frustumCulled = !1, d;
}
function en(e, t) {
	let r = ue(), i = (e) => [1, -1].flatMap((t) => [
		[
			1.98,
			.715,
			.64 * t,
			1,
			0
		],
		[
			-2.17,
			.895,
			.6 * t,
			-1,
			0
		],
		[
			1.77,
			.765,
			.77 * t,
			1,
			t > 0 ? 2 : 1
		],
		[
			e ? -2.17 : -2.135,
			e ? .87 : .93,
			.632 * t,
			-1,
			t > 0 ? 2 : 1
		],
		[
			.68,
			1.062,
			.925 * t,
			0,
			t > 0 ? 2 : 1
		],
		[
			-2.2,
			e ? .871 : .93,
			(e ? .506 : .452) * t,
			-1,
			3
		]
	]), a = i(!1), o = a.map((e) => e[4]), c = new n(new Float32Array(a.flatMap((e) => e.slice(0, 4))), 4), l = !1;
	r.setAttribute("at", c), r.setAttribute("kind", new n(new Float32Array(o), 1)), r.instanceCount = a.length;
	let u = new p(r, new s({
		uniforms: {
			...e,
			uOn: { value: 0 },
			uBrake: { value: 1 },
			uTurn: { value: new O() },
			uMuch: { value: t.night ?? 0 }
		},
		transparent: !0,
		depthWrite: !1,
		blending: 2,
		vertexShader: "uniform vec3 uTurn; uniform float uMuch; attribute vec4 at; attribute float kind; varying vec2 vQ; varying float vF, vK, vT; void main() { vT = kind; vec3 d = normalize(cameraPosition - at.xyz); vF = step(0., at.w); float side = at.w == 0. ? abs(d.z) * step(0., d.z * at.z) : d.x * at.w; vK = smoothstep(.15, .95, side); if (kind > .5) vK = smoothstep(-.1, .5, side) * (kind < 1.5 ? uTurn.x : kind < 2.5 ? uTurn.y : uTurn.z); vec4 q = viewMatrix * vec4(at.xyz, 1.); vQ = position.xy; float near = length(q.xyz); q.xyz *= 1. - min(.30, .05 * near) / near; q.xy += position.xy * (kind > .5 ? mix(.13, .30, uMuch) * (at.w == 0. ? .45 : 1.) : mix(.42, 1.15, vF)) * (.4 + .6 * vK); gl_Position = projectionMatrix * q; if (vK < .004) gl_Position = vec4(2., 2., 2., 1.); }",
		fragmentShader: "uniform float uOn, uMuch, uBrake; varying vec2 vQ; varying float vF, vK, vT; float hash(vec2 p) { return fract(sin(dot(p, vec2(12.9, 78.2))) * 43758.5); } void main() { float r = length(vQ); if (r > 1.) discard; float a = exp(-r * r * 60.) * mix(.25, 1.2, vF) + pow(1. - r, 4.) * mix(.14, .20, vF); vec3 c = mix(vec3(1., .05, .03) * uBrake, vec3(1., .97, .92), vF) * max(uOn, (1. - vF) * step(1.5, uBrake) * .7) * mix(uMuch, 1., (1. - vF) * step(1.5, uBrake) * .5); if (vT > .5) { a = exp(-r * r * 26.) * 1.5 + pow(1. - r, 3.) * .35; c = vT < 2.5 ? vec3(1., .36, .02) : vec3(.95, .97, 1.) * .8; } gl_FragColor = vec4(c * a * vK, 1.);" + N + "}"
	}));
	return u.frustumCulled = !1, u.renderOrder = 8, u.layers.enable(2), u.dress = (e) => {
		(e = !!e) !== l && (l = e, i(e).forEach((e, t) => c.setXYZW(t, e[0], e[1], e[2], e[3])), c.needsUpdate = !0);
	}, u;
}
// site3d/drive/traffic.js
var tn = [
	[
		.62,
		.62,
		.6
	],
	[
		.42,
		.43,
		.45
	],
	[
		.03,
		.03,
		.035
	],
	[
		.2,
		.01,
		.012
	],
	[
		.05,
		.1,
		.24
	],
	[
		.16,
		.17,
		.18
	],
	[
		.5,
		.47,
		.4
	],
	[
		.6,
		.6,
		.62
	],
	[
		.2,
		.05,
		.03
	],
	[
		.08,
		.16,
		.12
	]
], nn = [
	[
		.55,
		.06,
		.05
	],
	[
		.04,
		.22,
		.42
	],
	[
		.05,
		.3,
		.16
	]
], rn = [
	[
		.62,
		.3,
		.03
	],
	[
		.05,
		.2,
		.42
	],
	[
		.45,
		.06,
		.04
	]
], an = {
	saloon: [[
		2.18,
		.62,
		.66
	], [
		-2.2,
		.66,
		.86
	]],
	estate: [[
		2.18,
		.62,
		.66
	], [
		-2.05,
		.66,
		.95
	]],
	rickshaw: [[
		1.26,
		.05,
		.72
	], [
		-1.27,
		.5,
		.79
	]],
	lorry: [[
		3.88,
		.88,
		1.04
	], [
		-3.98,
		.93,
		.85
	]],
	bus: [[
		5.46,
		.92,
		.72
	], [
		-5.46,
		1.02,
		1
	]]
}, on = {
	saloon: 4.6,
	estate: 4.5,
	rickshaw: 2.6,
	lorry: 8,
	bus: 11
};
function sn(e, t, i, a, c, l) {
	let u = new r(), d = [], f = c.span ?? 470, m = -120, h = ((e) => () => (e = e * 16807 % 0x7fffffff) / 0x7fffffff)(73);
	for (let [e, t, n, r, i, o] of a) {
		let a = h() * 40, s = f / r;
		for (let l = 0; l < r; l++) {
			let r = i[Math.floor(h() * i.length)];
			d.push({
				kind: r,
				y: -e,
				way: t,
				speed: n,
				x: o || a + h() * s * .45,
				lead: o,
				tint: (r === "bus" ? nn : r === "lorry" ? rn : tn)[Math.floor(h() * 9) % (r === "bus" || r === "lorry" ? 3 : 10)],
				n: h()
			}), a += t < 0 && c.mine?.some((t) => t.oncoming && t.y === e) ? l % 2 ? s * 2 - 26 : 26 : s;
		}
	}
	let _ = {
		...e,
		uGlow: { value: c.night ?? 0 },
		uAmb: { value: new v(...c.ambient ?? [
			.4,
			.4,
			.4
		]) },
		uSunD: { value: c.sun ? {
			x: c.sun.dir[0],
			y: c.sun.dir[1],
			z: c.sun.dir[2]
		} : {
			x: 0,
			y: 1,
			z: 0
		} },
		uSunC: { value: new v(...c.sunOn ?? [
			0,
			0,
			0
		]) },
		uWet: { value: c.wet ?? 0 }
	}, y = "vec3 put(vec3 p, vec4 at) { p.xz *= at.w; vec4 w = lineAt(at.x); float c = cos(w.w), s = sin(w.w); p = vec3(p.x * c - p.z * s, p.y, p.z * c + p.x * s); return bent(vec3(at.x, 0., at.z)) + turned(p); }", b = new s({
		uniforms: _,
		defines: t ? { SKY: "" } : {},
		vertexShader: `${F} ${y} attribute vec4 color, at; attribute vec3 tint; varying vec4 vC; varying vec3 vN, vT; varying float vH, vO; void main() { vO = uv.x * uv.x; vC = vec4(color.rgb * color.rgb, color.a * 8.); vT = tint; vec3 n = normal; n.xz *= at.w; vN = n; vec3 p = put(position, at); vH = position.y; vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }`,
		fragmentShader: `${L} uniform vec3 uAmb, uSunC, uSunD; uniform float uGlow, uClip; varying vec4 vC; varying vec3 vN, vT; varying float vH, vO; void main() { if (vP.y < uClip) discard; float k = floor(vC.a + .5); vec3 N = normalize(vN), V = normalize(cameraPosition - vP), a = k == 1. ? vT : vC.rgb, sky = skyAt(normalize(vec3(N.x, abs(N.y) * .8 + .15, N.z)), 6.);
      float up = N.y * .5 + .5, low = smoothstep(.05, .9, vH); vec3 c = ${(c.dim ?? 1).toFixed(2)} * a * (mix(uAmb, sky, float(${+!!t}) * .5) * mix(.25, 1., up) * min(1., vO * 1.15) + uSunC * max(dot(N, uSunD), 0.) * smoothstep(.12, .5, vO)); vec3 R = reflect(-V, N); float f = pow(1. - max(dot(N, V), 0.), 5.);
      if (k == 1. || k == 2.) { float hot = max(dot(R, uSunD), 0.); c += uSunC * (pow(hot, 420.) * 9. + pow(hot, 40.) * .22) * smoothstep(.1, .5, vO); } // the sun itself, small and sharp, in paint and glass
      if (k == 1. || k == 2. || k == 3.) c += min(skyAt(normalize(vec3(R.x, abs(R.y) + .02, R.z)), 2.), vec3(1.1)) * (k == 3. ? a * .7 : vec3((k == 2. ? .06 : .045) + .8 * f)) * mix(.3, 1., low) * smoothstep(.02, .45, vO);
      if (k == 4.) c = mix(a * .5 * sky + .1, a * 7., uGlow); if (k == 5.) c = a * mix(.16, 2.6, uGlow); if (k == 6.) c = mix(vec3(.03), a * .9, uGlow); gl_FragColor = vec4(air(c), 1.);` + N + "}"
	}), S = [];
	i.scene.updateMatrixWorld(!0), i.scene.traverse((e) => {
		let t = e.isMesh && e.material.name;
		if (!t) return;
		let r = t.replace("-far", ""), i = d.filter((e) => e.kind === r);
		if (!i.length) return;
		let a = e.geometry.clone();
		for (let [e, t] of [
			["position", 3],
			["normal", 3],
			["uv", 2]
		]) {
			let n = a.attributes[e], r = new Float32Array(n.count * t);
			for (let e = 0; e < n.count; e++) for (let i = 0; i < t; i++) r[e * t + i] = n.getComponent(e, i);
			a.setAttribute(e, new g(r, t));
		}
		a.applyMatrix4(e.matrixWorld);
		let s = new o();
		s.index = a.index;
		for (let e of [
			"position",
			"normal",
			"color",
			"uv"
		]) s.setAttribute(e, a.attributes[e]);
		let c = new n(new Float32Array(i.length * 4), 4).setUsage(x), f = new n(new Float32Array(i.length * 3), 3).setUsage(x);
		s.setAttribute("at", c), s.setAttribute("tint", f), s.instanceCount = 0;
		let m = new p(s, b);
		m.frustumCulled = !1, m.layers.enable(l), m.visible = !1, u.add(m), S.push({
			at: c,
			tint: f,
			mine: i,
			m,
			g: s,
			far: t !== r
		});
	});
	let C = () => {
		let e = new o();
		return e.setAttribute("position", new g(new Float32Array([
			-1,
			-1,
			0,
			1,
			-1,
			0,
			1,
			1,
			0,
			-1,
			1,
			0
		]), 3)), e.setIndex([
			0,
			1,
			2,
			0,
			2,
			3
		]), e;
	}, w = C(), T = new n(new Float32Array(d.length * 4), 4).setUsage(x);
	w.setAttribute("at", T), w.setAttribute("len", new n(new Float32Array(d.map((e) => on[e.kind])), 1)), w.instanceCount = d.length;
	let E = new p(w, new s({
		uniforms: _,
		transparent: !0,
		depthWrite: !1,
		vertexShader: `${F} ${y} attribute vec4 at; attribute float len; varying vec2 vQ; void main() { vQ = position.xy; vec3 p = put(vec3(position.x * (len * .5 + .55), .012, -position.y * 1.35), at); vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }`,
		fragmentShader: "varying vec2 vQ; varying float vFar; void main() { vec2 d = smoothstep(vec2(1.), vec2(.35), abs(vQ)); gl_FragColor = vec4(0., 0., 0., d.x * d.y * .72 * smoothstep(260., 60., vFar)); }"
	}));
	E.frustumCulled = !1, E.renderOrder = 1, u.add(E);
	let D = c.night ?? 0, O;
	if (D > .05) {
		let e = C(), r = d.length * 4, i = [], a = [];
		for (let e of d) for (let [t, [n, r, o]] of an[e.kind].entries()) for (let e of [-1, 1]) i.push(n, o, r * e, t ? .55 : 1.25), a.push(...t ? [
			.85,
			.04,
			.02
		] : [
			1,
			.93,
			.78
		]);
		O = new n(new Float32Array(r * 4), 4).setUsage(x), e.setAttribute("at", O), e.setAttribute("off", new n(new Float32Array(i), 4)), e.setAttribute("tint", new n(new Float32Array(a), 3)), e.instanceCount = r;
		let o = new p(e, new s({
			uniforms: _,
			defines: t ? { SKY: "" } : {},
			transparent: !0,
			depthWrite: !1,
			blending: 2,
			vertexShader: `${F} ${y} attribute vec4 at, off; attribute vec3 tint; varying vec2 vQ; varying vec3 vC; void main() { vec3 p = put(off.xyz, at); vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); vec3 d = normalize(cameraPosition - p); float face = d.x * at.w * sign(off.x), front = step(0., off.x); float k = smoothstep(.0, mix(.5, .85, front), face); vC = tint * k; vQ = position.xy; float s = off.w * (.35 + vFar * .010) * k; q.xy += position.xy * s; q.z += .15; gl_Position = projectionMatrix * q; }`,
			fragmentShader: `${L} uniform float uGlow, uWet; varying vec2 vQ; varying vec3 vC; void main() { float r = length(vQ); if (r > 1.) discard; float a = exp(-r * r * 30.) * 2.4 + pow(1. - r, 3.) * mix(.10, .30, uWet); gl_FragColor = vec4(vC * a * uGlow * exp(-pow(max(0., vFar - uFog.y) * uFog.x, 1.25) * .5), 1.);` + N + "}"
		}));
		o.frustumCulled = !1, o.renderOrder = 8, o.layers.enable(l), u.add(o);
	}
	let k = 0;
	for (let e of d) Object.assign(e, {
		v: e.speed,
		over: 0,
		wish: 0,
		stuck: 0,
		dodge: 0
	});
	let A = (e, t, n) => n && !e.lead && e.y * Math.sign(n.z) > 1.4 && e.y * Math.sign(n.z) < Math.abs(n.z) + 2 && Math.abs(e.x - n.x) < on[e.kind] / 2 + 3.4 ? -60 : 0, j = 0;
	return {
		group: u,
		all: d,
		long: on,
		get passed() {
			return j;
		},
		clear({ y: e, oncoming: t }, n) {
			let r = "";
			for (let t of d) {
				if (Math.abs(t.y + t.over + e) > 1.75) continue;
				let i = on[t.kind] / 2 + 2.3, a = t.way * t.v - n;
				(t.x >= 0 ? t.x - i < 3 + Math.max(0, -a) * (t.way < 0 ? 6.5 : 1.5) : -t.x - i < 2.5 + Math.max(0, a) * 1.8) && (r = t.way < 0 ? "oncoming" : "beside");
			}
			return r;
		},
		step(e, t, { me: n = 0, manual: r = !1, side: i = null, bend: a = null } = {}) {
			k += e;
			let o = {
				gap: 1e3,
				speed: 0,
				kind: "",
				right: -99,
				left: 99
			};
			for (let i of d) {
				if (i.lead && !r) {
					i.free = !1, i.v = t, i.x += (i.lead + 7 * Math.sin(k * .11 + i.n * 6) - i.x) * (1 - Math.exp(-.5 * e)), i.over += (0 - i.over) * (1 - Math.exp(-e));
					continue;
				}
				i.lead && !i.free && (i.free = !0, i.cruise = Math.max((c.limit ?? 40) / 3.6 * (.78 + .1 * (i.n % 3)), t * .8));
				let s = i.lead ? i.cruise : i.speed;
				a && (s = Math.min(s, Math.sqrt(2.3 / Math.max(1e-5, 2 * Math.abs(a(i.x + 8 * i.way))))));
				let l = on[i.kind] / 2;
				for (let e of d) if (e !== i && e.way === i.way && Math.abs(e.y - i.y) < 1.75) {
					let t = (e.x - i.x) * i.way;
					t > 0 && t < 40 && (s = Math.min(s, Math.max(0, e.v + (t - l - on[e.kind] / 2 - 4) * .5)));
				}
				let u = Math.abs(i.y + i.over + n) < 1.55 + (i.kind === "bus" || i.kind === "lorry" ? .45 : .1), p = -i.x * i.way, h = p - l - 2.3;
				if (u && r && p > 0 && p < 45 && (s = Math.min(s, Math.max(0, (i.way > 0 ? t : 0) + (h - (i.way > 0 ? 4 : 9)) * .6))), r && i.way < 0 && u && h < 9 && i.v < .8 && t < 1.5 ? i.stuck += e : u || (i.stuck = 0), i.stuck > 1.6 && i.dodge <= 0 && (i.dodge = 9), i.dodge > 0 && (i.dodge -= e, h < 7 && u && (s = -1.8), i.x < -9 && (i.dodge = 0)), i.v += Math.max((i.lead ? -4.5 : -7.5) * e, Math.min(2.2 * e, s - i.v)), i.x += (i.way * i.v - t) * e, i.way > 0 && (i.x > 3 ? i.front = !0 : i.x < -3 && i.front && (i.front = !1, r && j++)), (i.x < m || i.x > m + f) && (i.front = !1, i.x = ((i.x - m) % f + f) % f + m, i.v = i.lead ? i.cruise : i.speed), i.wish > 0 && (i.wish -= e), i.over += ((i.dodge > 0 ? -Math.sign(i.y) * 3.3 : i.wish > 0 ? -1.15 * i.way : 0) - i.over) * (1 - Math.exp(-1.4 * e)), Math.abs(i.x) < l + 2.25) {
					let e = -(i.y + i.over), t = 1.86 + (i.kind === "bus" || i.kind === "lorry" ? .34 : i.kind === "rickshaw" ? -.22 : 0);
					e < n ? o.right = Math.max(o.right, e + t) : o.left = Math.min(o.left, e - t);
				}
				let g = i.x - l - 2.3;
				u && i.x > 0 && g < o.gap && (o.gap = g, o.speed = i.way * i.v, o.kind = i.kind);
			}
			let s = (e) => e.y + e.over + Math.sin(k * .4 + e.n * 9) * .08;
			for (let e of S) {
				let t = 0;
				e.mine.forEach((n, r) => {
					A(n, r, i) || Math.abs(n.x) > 46 !== e.far || (e.at.setXYZW(t, n.x, 0, s(n), n.way), e.tint.setXYZ(t++, ...n.tint));
				}), e.g.instanceCount = t, e.m.visible = t > 0, e.at.needsUpdate = e.tint.needsUpdate = !0;
			}
			return d.forEach((e, t) => {
				let n = s(e) + A(e, t, i);
				if (T.setXYZW(t, e.x, 0, n, e.way), O) for (let r = 0; r < 4; r++) O.setXYZW(t * 4 + r, e.x, 0, n, e.way);
			}), T.needsUpdate = !0, O && (O.needsUpdate = !0), o;
		},
		hear(e) {
			let t = null;
			for (let n of d) n.way > 0 && n.x > 4 && n.x < 55 && Math.abs(n.y + e) < 2 && (!t || n.x < t.x) && (t = n);
			return t && (t.wish = 6), t?.kind;
		},
		close() {
			u.traverse((e) => {
				e.geometry?.dispose(), e.material?.dispose();
			});
		}
	};
}
var cn = {
	from_: .35,
	to: 1.45359,
	tail: 1.47359,
	end: 1.97581
}, ln, un = 0, dn = () => ln ??= new (globalThis.AudioContext ?? globalThis.webkitAudioContext)(), er = () => {
	let e = dn();
	return e.state !== "running" && e.resume().catch(() => {}), e;
}, tr = (e) => {
	(un += e) && er();
};
for (let e of [
	"pointerdown",
	"pointerup",
	"keydown"
]) globalThis.addEventListener?.(e, () => {
	ln && un && ln.state !== "running" && ln.resume().catch(() => {});
}, {
	capture: !0,
	passive: !0
});
// site3d/horn.js
var Y, nr, rr, ir, ar = () => {
	if (!Y) {
		Y = er(), rr = Y.createDynamicsCompressor(), rr.threshold.value = -14, rr.connect(Y.destination);
		let e = Y.sampleRate * 1.1, t = Y.createBuffer(2, e, Y.sampleRate);
		for (let n = 0; n < 2; n++) {
			let r = t.getChannelData(n);
			for (let t = 0; t < e; t++) r[t] = (Math.random() * 2 - 1) * Math.exp(-t / Y.sampleRate * 5.2) * Math.min(1, t / 900);
		}
		ir = Y.createConvolver(), ir.buffer = t, ir.connect(rr);
	}
	return er(), Y;
};
async function or(e = "") {
	return nr ??= te(e + "world/horn.wav?v=2").then((e) => e.arrayBuffer()).then((e) => ar().decodeAudioData(e)).catch((e) => {
		throw nr = null, e;
	});
}
function sr(e = "", { room: t = .12, inside: n = !1 } = {}) {
	let r = ar(), i = !1, a = () => {
		i = !0;
	};
	or(e).then((e) => {
		if (i && performance.now() - o > 600) return;
		let s = r.createGain(), c = r.createBiquadFilter(), l = r.createGain(), u = r.createBufferSource(), d = r.currentTime;
		c.type = "lowpass", c.frequency.value = n ? 1700 : 9e3, l.gain.value = t, u.buffer = e, u.loop = !0, u.loopStart = cn.from_, u.loopEnd = cn.to, s.gain.value = n ? .55 : .85, u.connect(c).connect(s).connect(rr), s.connect(l).connect(ir), u.start(d), a = () => {
			let t = Math.max(r.currentTime, d + .09), n = r.createBufferSource(), i = r.createGain();
			n.buffer = e, i.gain.setValueAtTime(0, t), i.gain.linearRampToValueAtTime(s.gain.value, t + .02), n.connect(i).connect(c), c.connect(i.context.createGain()), i.disconnect(), i.connect(rr), i.connect(l), s.gain.setValueAtTime(s.gain.value, t), s.gain.linearRampToValueAtTime(0, t + .025), n.start(t, cn.tail), u.stop(t + .04);
		}, i && a();
	}).catch(() => {});
	let o = performance.now();
	return () => {
		i || (i = !0, a());
	};
}
// site3d/drive/sound.js
var X = (e, t, n) => {
	let r = e.createBuffer(2, e.sampleRate * t, e.sampleRate);
	for (let t = 0; t < 2; t++) n(r.getChannelData(t), e.sampleRate);
	return r;
}, cr = (e, t) => {
	for (let n = 0; n < t; n++) {
		let r = n / t;
		e[n] = e[n] * r + e[e.length - t + n] * (1 - r);
	}
}, lr = null, ur = (e) => lr ??= {
	white: X(e, 4, (e) => {
		for (let t = 0; t < e.length; t++) e[t] = Math.random() * 2 - 1;
		cr(e, 4e3);
	}),
	brown: X(e, 6, (e) => {
		let t = 0;
		for (let n = 0; n < e.length; n++) t = (t + .02 * (Math.random() * 2 - 1)) / 1.02, e[n] = t * 3.5;
		cr(e, 9e3);
	}),
	drops: X(e, 5, (e, t) => {
		for (let n = 0; n < 5200; n++) {
			let n = Math.floor(Math.random() * (e.length - 900)), r = 900 + Math.random() * 5200, i = Math.random() ** 3 * .5, a = 60 + Math.random() * 500;
			for (let o = 0; o < a; o++) e[n + o] += Math.sin(o / t * r * 6.283) * i * Math.exp(-o / a * 6);
		}
	}),
	roof: X(e, 5, (e, t) => {
		for (let n = 0; n < 1500; n++) {
			let n = Math.floor(Math.random() * (e.length - 2600)), r = 130 + Math.random() * 420, i = Math.random() ** 2.5 * .7, a = 500 + Math.random() * 1600;
			for (let o = 0; o < a; o++) e[n + o] += (Math.sin(o / t * r * 6.283) * .8 + (Math.random() - .5) * .7 * Math.exp(-o / 90)) * i * Math.exp(-o / a * 7);
		}
	})
};
function dr(e, t, n = "") {
	let r = dn(), { white: i, brown: a, drops: o, roof: s } = ur(r), c = [], l = r.createGain(), u = r.createDynamicsCompressor();
	l.gain.value = 0, l.connect(u).connect(r.destination);
	let d = r.createBiquadFilter();
	d.type = "lowpass", d.frequency.value = 14e3, d.connect(l);
	let f = (e, t, n, i, a = d) => {
		let o = r.createBufferSource(), s = r.createBiquadFilter(), l = r.createGain();
		return o.buffer = e, o.loop = !0, s.type = t, s.frequency.value = n, s.Q.value = i, l.gain.value = 0, o.connect(s).connect(l).connect(a), o.start(0, Math.random() * 3), c.push(o), {
			g: l.gain,
			f: s.frequency,
			s: o
		};
	}, p = /* @__PURE__ */ new Float32Array(40), m = /* @__PURE__ */ new Float32Array(40);
	for (let e = 1; e < 40; e++) {
		let t = e % 3 == 0;
		m[e] = (t ? 1 / (e / 3) ** .95 : .16 / e ** .7) * (.8 + .4 * Math.abs(Math.sin(e * 7.1))), p[e] = m[e] * Math.sin(e * 3.3) * .5;
	}
	let h = r.createPeriodicWave(p, m), g = r.createBiquadFilter(), _ = r.createGain(), v = r.createBiquadFilter(), y = [0, 5].map((e) => {
		let t = r.createOscillator();
		return t.setPeriodicWave(h), t.frequency.value = 7, t.detune.value = e, t.connect(g), t.start(), c.push(t), t;
	});
	g.type = "lowpass", g.frequency.value = 400, g.Q.value = .7, v.type = "peaking", v.frequency.value = 95, v.gain.value = 7, v.Q.value = 1.1, _.gain.value = 0, g.connect(v).connect(_).connect(l);
	let b = f(i, "bandpass", 420, 1.2, l), x = {
		tyre: f(a, "lowpass", 420, .5),
		hiss: f(i, "highpass", 2600, .4),
		wind: f(a, "bandpass", 480, .6),
		rain: f(i, "bandpass", 5200, .35),
		drops: f(o, "highpass", 700, .3),
		roof: f(s, "lowpass", 1600, .4, l),
		city: f(a, "bandpass", 210, .5),
		sea: f(i, "lowpass", 700, .3)
	}, S = !1, C = 0, w = 4, T = null;
	or(n).then((e) => {
		T = e;
	}).catch(() => {});
	let E = () => {
		if (!S || !T || e !== "city") return;
		let t = 1 + Math.floor(Math.random() * 3), n = [
			.82,
			.94,
			1.06,
			1.22,
			1.35
		][Math.floor(Math.random() * 5)], i = .03 + Math.random() * .06, a = r.createBiquadFilter(), o = r.createStereoPanner();
		a.type = "lowpass", a.frequency.value = 1300 + Math.random() * 1600, o.pan.value = Math.random() * 1.6 - .8, a.connect(o).connect(d);
		let s = r.currentTime + .02;
		for (let e = 0; e < t; e++) {
			let e = .1 + Math.random() * .3, t = r.createBufferSource(), o = r.createGain();
			t.buffer = T, t.playbackRate.value = n, o.gain.setValueAtTime(i, s), o.gain.setValueAtTime(i, s + e), o.gain.linearRampToValueAtTime(0, s + e + .05), t.connect(o).connect(a), t.start(s, 0), t.stop(s + e + .06), s += e + .14;
		}
	}, D = [1180, 1540].map((e) => f(i, "bandpass", e, 26, l)), O = f(a, "highpass", 300, .5, l), k = r.createOscillator(), A = r.createGain();
	k.type = "sine", k.frequency.value = 3e3, A.gain.value = 0, k.connect(A).connect(l), k.start(), c.push(k);
	let j = !1, M = 0, N = (e) => {
		let t = r.createBufferSource(), n = r.createBiquadFilter(), a = r.createGain(), o = r.currentTime;
		t.buffer = i, n.type = "bandpass", n.frequency.value = e ? 2300 : 1700, n.Q.value = 6, a.gain.setValueAtTime(.5, o), a.gain.exponentialRampToValueAtTime(.001, o + .035), t.connect(n).connect(a).connect(l), t.start(o, Math.random()), t.stop(o + .04);
	}, P = (e, t, n = .12) => e.setTargetAtTime(t, r.currentTime, n);
	return {
		get on() {
			return S;
		},
		set(e) {
			e !== S && tr(e ? 1 : -1), S = e, P(l.gain, e ? .85 : 0, .25);
		},
		step(e, { rpm: n, load: r, speed: i, inside: a, squeal: o = 0, edge: s = 0, blink: c = 0 }) {
			if (!S) return;
			for (let [e, t] of D.entries()) P(t.g, o * (a ? .35 : .8) * (e ? .6 : 1), .05), P(t.f, (e ? 1540 : 1180) * (.94 + .12 * o + .02 * Math.sin(C * 31)), .05);
			if (P(O.g, s * .5, .04), M += (r * Math.min(1, n / 2600) - M) * Math.min(1, e * (r > M ? 1.8 : 4)), P(k.frequency, 2600 + M * 4200, .1), P(A.gain, M * M * .006 * (a ? .4 : 1), .1), c) {
				let e = C * 1.45 % 1 < .5;
				e !== j && (j = e, a || i < 9) && N(e);
			}
			C += e;
			let l = n / 120, u = Math.min(1, i / 28), f = +!!a;
			for (let e of y) P(e.frequency, l * (1 + .003 * Math.sin(C * 9)), .05);
			P(g.frequency, 240 + n * .16 + r * 900 - f * 120, .1), P(_.gain, (.085 + .11 * r + 18e-6 * n) * (f ? .8 : 1), .1), P(b.g, r * .05 * (f ? .5 : 1)), P(b.f, 260 + n * .12), P(d.frequency, f ? 1500 : 14e3, .2);
			let p = +!!t.rain;
			P(x.tyre.g, u * (f ? .75 : .42)), P(x.tyre.f, 160 + u * 420), P(x.hiss.g, p * u * .055 * (f ? .5 : 1)), P(x.wind.g, u * u * (.5 + (t.wind ?? 0) * .5) + (t.wind ?? 0) * .1 * (1 + .6 * Math.sin(C * .5))), P(x.wind.f, 300 + u * 520), P(x.rain.g, (t.rain ?? 0) * .04), P(x.drops.g, (t.rain ?? 0) * (f ? .1 : .2)), P(x.roof.g, (t.rain ?? 0) * f * .34), P(x.city.g, (t.city ?? 0) * .5);
			let m = .5 + .5 * Math.sin(C * .55) * Math.sin(C * .23 + 1);
			P(x.sea.g, (t.sea ?? 0) * (.03 + .1 * m * m), .4), P(x.sea.f, 500 + 900 * m, .4), C > w && (w = C + 3 + Math.random() * 7, E());
		},
		close() {
			S && tr(-1), S = !1, P(l.gain, 0, .06), setTimeout(() => {
				for (let e of c) try {
					e.stop();
				} catch {}
				u.disconnect();
			}, 350);
		}
	};
}
// site3d/drive/wheel.js
var Z = w.clamp, Q = w.damp, ei = 2.651, ti = 1310, ni = 71064;
function ri(e) {
	let t = {
		gas: 0,
		brake: 0,
		hand: 0,
		left: 0,
		right: 0,
		wheel: null
	}, n = {
		own: !1,
		y: 0,
		yaw: 0,
		slip: 0,
		steer: 0,
		front: 0,
		side: 0,
		brake: 0,
		squeal: 0,
		edge: 0,
		soft: !1,
		idle: 0,
		reverse: !1,
		easy: !0,
		lane: 0,
		vy: 0,
		hold: 0
	}, r = e.mine ?? [{ y: 0 }], i = Math.max(0, r.findIndex((e) => e.y === 0)), a = () => r.reduce((e, t, i) => Math.abs(t.y - n.y) < Math.abs(r[e].y - n.y) ? i : e, 0);
	n.lane = i;
	let o = 0;
	return {
		inp: t,
		s: n,
		take(e = 0) {
			n.own || (n.own = !0, n.idle = 0, n.hold = Math.max(0, e), n.lane = a());
		},
		mode(e) {
			n.easy = e, n.lane = a(), n.vy = 0, t.wheel = null, t.left = t.right = 0;
		},
		give() {
			n.own = !1, n.lane = i, Object.assign(t, {
				gas: 0,
				brake: 0,
				hand: 0,
				left: 0,
				right: 0,
				wheel: null
			});
		},
		step(i, a, s, { calm: c = 99, most: l = 99, lat: u = 0 } = {}) {
			let d = n.own && n.easy, f = d ? 0 : t.wheel ?? t.right - t.left, p = Math.abs(f) > .01 ? 3.4 : 5.5;
			if (n.steer = t.wheel === null ? n.steer + Z(f - n.steer, -p * i, p * i) : Q(n.steer, f, 14, i), n.edge = Q(n.edge, 0, 8, i), n.soft = !1, !n.own) {
				let e = Q(n.y, 0, .8, i), t = Math.max(3, Math.abs(a));
				return n.yaw = Q(n.yaw, Z((n.y - e) / Math.max(i, .001) / t, -.2, .2), 5, i), n.y = e, n.slip = Q(n.slip, 0, 4, i), n.front = Q(n.front, 0, 6, i), n.side = 0, n.brake = 0, n.squeal = 0, null;
			}
			let m = Math.abs(a), h = e.wet ? 6.6 : 8.6, g = Math.min(.55, Math.atan(5.4 * ei / Math.max(1, a * a)));
			n.front = n.steer * g;
			let _ = 0, v = e.top ?? 28;
			t.gas > 0 && a < 0 ? _ += 4 : t.gas > 0 && (_ += t.gas * Math.min(3.5, ni / ti / Math.max(2, a)) * Z((v - a) / 2.5, 0, 1)), _ -= Math.sign(a) * Math.min(m * 4, .16 + 3e-4 * a * a + (t.gas ? 0 : .22));
			let y = t.brake * h * .92 + t.hand * h * .5;
			if (n.brake = t.brake || t.hand ? 1 : 0, a < .15 && t.brake > 0 ? (o += i) > .45 && (n.reverse = !0) : t.brake === 0 && (o = 0), t.gas > 0 && (n.reverse = !1), n.reverse && t.brake > 0 && !t.hand && (_ = a > -3.2 ? -1.7 : 0, y = 0, n.brake = 0), n.reverse && t.gas === 0 && t.brake === 0 && a < 0 && (_ = Math.min(2.4, -a / Math.max(i, .001))), d && !t.gas && !t.brake && !t.hand && !n.reverse && a > -.05) {
				let e = Math.min(n.hold, c);
				s && s.gap < 70 && (e = Math.min(e, Math.max(0, s.speed + (s.gap - 4 - m * .6) * .35))), _ = Z((e - a) * 1.1, -4.6, 1.7), n.brake = +(_ < -1.1);
			}
			let b = a + _ * i;
			if (y && (b = Math.abs(b) < y * i ? 0 : b - Math.sign(b) * y * i), s && b > 0) {
				let e = Math.max(0, s.gap - 1.9), t = Math.max(0, s.speed) + Math.sqrt(15 * e) * (s.speed < 0 ? .75 : 1);
				b > t && (a > t + .4 ? (b = Math.max(t, a - 9.5 * i), n.brake = 1) : b = t, n.soft = !0), s.gap < 1.1 && (b = Math.min(b, Math.max(0, s.speed)));
			}
			b > l && (a > l + .4 ? (b = Math.max(l, a - 6.5 * i), n.brake = 1) : b = l, n.hold = Math.min(n.hold, Math.max(b, l)));
			let x = Z((Math.abs(u) - 4.4) * .4, 0, .8);
			if (t.gas ? n.hold = Math.max(4.2, b) : (t.brake || t.hand) && (n.hold = Math.max(0, b < .6 ? 0 : b)), d) {
				let t = r[n.lane].y - n.y, a = Math.min(2.5, m * .32), o = n.yaw;
				n.vy += Z(Z(t * 1.25, -a, a) - n.vy, -3.4 * i, 3.4 * i), n.y += n.vy * i * Math.min(1, m), n.yaw = Q(n.yaw, -Math.asin(Z(n.vy / Math.max(m, 4), -.3, .3)), 14, i);
				let s = i ? (n.yaw - o) / i : 0;
				return n.front = Q(n.front, Math.atan(ei * s / Math.max(m, 3)), 9, i), n.steer = Q(n.steer, Z(n.front / g * .8, -1, 1), 9, i), n.side = m * s, n.slip = Q(n.slip, Z(n.side * .0045, -.03, .03), 4.5, i), n.squeal = Math.max(x, y > h * .8 && m > 7 ? .35 : 0) * (e.wet ? .25 : 1), b;
			}
			let S = b / ei * Math.tan(n.front);
			n.yaw += S * i, Math.abs(f) < .02 && (n.yaw = Q(n.yaw, 0, 1.9 * Math.min(1, m / 5), i)), n.yaw = Z(n.yaw, -.42, .42), n.side = b * S, n.slip = Q(n.slip, t.hand && m > 4 ? Z(n.steer * .34 + (Math.abs(n.steer) < .05 ? .02 : 0), -.34, .34) * Math.min(1, m / 11) : Z(n.side * .0045, -.03, .03), t.hand ? 3.2 : 4.5, i), n.y -= b * Math.sin(n.yaw) * i, Math.abs(u) > 3.4 && (n.y += Math.sign(u) * (Math.abs(u) - 3.4) * .28 * i);
			let [C, w] = e.room;
			if (s && s.right < s.left && (C = Math.max(C, Math.min(s.right, n.y + 2 * i)), w = Math.min(w, Math.max(s.left, n.y - 2 * i))), n.y > w || n.y < C) {
				let e = n.y > w ? -1 : 1;
				n.y = Z(n.y, C, w), n.yaw * e < 0 && (n.yaw = Q(n.yaw, 0, 7, i)), n.edge = Math.min(1, m / 8), b > 0 && (b -= Math.min(b, 1.6 * i));
			}
			return n.squeal = Z((t.hand && m > 3 ? .8 : 0) + (y > h * .8 && m > 7 ? .35 : 0) + (Math.abs(n.side + u) - 4.4) * .5, 0, 1) * (e.wet ? .25 : 1), b;
		}
	};
}
// site3d/drive/drive.js
var ii = [
	4.15,
	2.37,
	1.56,
	1.16,
	.86,
	.69
].map((e) => e * 3.87 / (2 * Math.PI * .316) * 60), ai = w.damp, $ = w.clamp;
async function oi(e, t) {
	let n = await createImageBitmap(e), r = new OffscreenCanvas(256, n.height).getContext("2d", { willReadFrequently: !0 });
	r.drawImage(n, 0, 0, 256, n.height);
	let [i, a] = t.road, o = (e) => (1 - (e - i) / (a - i)) * n.height, s = Math.round(o(1)), c = Math.max(1, Math.round(o(-1)) - s), l = r.getImageData(0, s, 256, c).data, u = /* @__PURE__ */ new Float32Array(256);
	for (let e = 0; e < 256; e++) {
		let t = 0;
		for (let n = 0; n < c; n++) {
			let r = (n * 256 + e) * 4;
			t += l[r] ** 2 + l[r + 1] ** 2 + l[r + 2] ** 2;
		}
		u[e] = t;
	}
	let d = u.reduce((e, t) => e + t, 0) / 256 || 1;
	return (e) => {
		let n = e / t.L % 1 * 256, r = Math.floor(n), i = n - r;
		return (u[r % 256] * (1 - i) + u[(r + 1) % 256] * i) / d;
	};
}
var si = {
	facts: 20,
	walls: 1300,
	sheet: 700,
	light: 60,
	tar: 370,
	grain: 60,
	sky: 1100,
	cars: 3e3,
	rest: 800
}, ci = (e) => (t) => `${e}world/${t}?v=7`, li = (e, t) => Promise.race([e, new Promise((e) => setTimeout(e, t))]), ui = (e, t) => {
	let n = ae[e];
	return {
		facts: e + ".json",
		walls: e + ".glb",
		sheet: (n.sheet ?? e) + "-sheet.webp",
		light: e + "-road.webp",
		tar: "tar.webp",
		grain: "tar-n.webp",
		...n.sky ? { sky: n.sky + ".hdr" } : {},
		...n.lanesUsed ? { cars: t ? "traffic-lite.glb" : "traffic.glb" } : {}
	};
}, di = (e, t) => Object.entries(e.plants ?? {}).filter(([t, n]) => n.length && e.trees[t]).map(([n, r]) => [
	n,
	r,
	`${e.trees[n].file ?? `${t}-${n}`}.webp`
]);
async function ea(e, { base: t, lite: n, signal: r }) {
	let i = ci(t), a = {
		priority: "low",
		keep: !0,
		signal: r
	}, o = ae[e], s = (e) => Promise.all(e.map((e) => te(i(e), a)));
	await s(Object.values(ui(e, n)));
	let c = await R(i(e + ".json"), a);
	c.set && (c.trees = await R(i(`plants-${c.set}.json`), a)), await s([...di(c, e).map((e) => e[2]), ...o.ring ? [o.ring + "-ring.webp", o.ring + "-ring.json"] : []]);
}
var ta = null;
async function na(e, { base: t, lite: n, signal: r, onProgress: i = () => {} }) {
	let a = ae[e], o = ci(t), s = ui(e, n), c = Object.fromEntries([...Object.keys(s), "rest"].map((e) => [e, 0])), l = Object.keys(c).reduce((e, t) => e + si[t], 0), u = 0, d = (e) => (t) => {
		c[e] = t;
		let n = 0;
		for (let e in c) n += si[e] * c[e];
		n / l > u && i(u = n / l);
	}, f = (e, t) => U(o(s[e]), {
		...t,
		tell: d(e),
		signal: r
	}), p = (e) => ne(new j().setMeshoptDecoder(M), o(s[e]), d(e), r), m = R(o(s.facts), {
		signal: r,
		onProgress: d("facts")
	}).then(async (t) => {
		t.set && (t.trees = await R(o(`plants-${t.set}.json`), { signal: r }));
		let n = di(t, e), i = n.length + +!!a.ring + 1, c = 0, l = (e) => (d("rest")(++c / i), e), [u, f, p] = await Promise.all([
			oi(await te(o(s.light), { signal: r }), t).then(l),
			Promise.all(n.map(async ([e, t, n]) => l([
				e,
				t,
				await U(o(n), {
					aniso: 4,
					signal: r
				})
			]))),
			a.ring ? Promise.all([U(o(a.ring + "-ring.webp"), {
				repeat: !0,
				aniso: 2,
				signal: r
			}), R(o(a.ring + "-ring.json"), { signal: r })]).then(([e, t]) => l(Object.assign(e, { facts: t }))) : null
		]);
		return {
			J: t,
			glow: u,
			plant: f,
			ringT: p
		};
	}), [h, g, _, v, y, b, x, S] = await Promise.all([
		m,
		p("walls"),
		f("sheet", {
			color: !0,
			flip: !1,
			aniso: n ? 4 : 12
		}),
		f("light", { repeat: !0 }),
		f("tar", {
			color: !0,
			repeat: "both",
			aniso: n ? 6 : 16
		}),
		f("grain", {
			repeat: "both",
			aniso: 4
		}),
		s.sky ? ne(new A(), o(s.sky), d("sky"), r) : null,
		s.cars ? te(o(s.cars), {
			onProgress: d("cars"),
			signal: r
		}).then(() => ta ??= ne(new j().setMeshoptDecoder(M), o(s.cars)).catch((e) => {
			throw ta = null, e;
		})) : null
	]);
	return {
		...h,
		G: g,
		sheet: _,
		light: v,
		tarC: y,
		tarN: b,
		skyT: x,
		GT: S
	};
}
async function ra(t, n, { J: r, G: a, sheet: o, light: s, tarC: c, tarN: u, skyT: f, GT: p, glow: m, plant: h, ringT: g }, v) {
	let y = ae[n], { gl: b, cam: x, lite: S, pm: C, chore: w } = t, T = {
		day: -5.5505,
		dubai: -5.5505,
		dusk: -2.0249,
		coast: -2.0249,
		noon: -3.1416
	}[r.set ?? n], E = !!f, k = [
		o,
		s,
		c,
		u,
		f,
		g,
		...h.map((e) => e[2])
	].filter(Boolean), A = new i(), j = new e("#fff", 0), M = new _(8, 8, { type: d }), N = [], P = {
		P: y,
		name: n,
		J: r,
		extra: N,
		glow: m,
		has: E
	};
	j.castShadow = !0;
	for (let e of [2, 9]) j.layers.enable(e);
	A.add(j), P.close = () => {
		M.dispose();
		for (let e of [
			P.w?.sky,
			P.w?.walls.g,
			P.w?.road.m,
			...N
		]) e && (e.removeFromParent(), e.traverse((e) => {
			e.material?.dispose?.();
		}), e.geometry?.dispose());
		a.scene.traverse((e) => e.geometry?.dispose()), P.others && (P.others.group.removeFromParent(), P.others.close());
		for (let e of k) e.dispose();
		P.sides?.dispose(), P.env?.dispose(), P.crisp?.dispose();
	};
	let F = async (e) => {
		await Promise.all(e.map(w)), v?.throwIfAborted();
	};
	try {
		f && (f.mapping = 300, f.wrapS = l, f.generateMipmaps = !0, f.minFilter = D, f.needsUpdate = !0);
		let e = P.U = oe(y, f), n, i;
		await F([
			...k.map((e) => () => b.initTexture(e)),
			() => {
				n = P.w = {
					sky: W(e, E, y.ridge, g && {
						tex: g,
						...g.facts,
						power: y.ringPower
					}),
					walls: le(e, E, a, o, r, y.sea?.lake ? y.sea.level : void 0),
					road: it(e, E, y, r, s, {
						color: c,
						normal: u
					})
				}, i = P.only = [n.road.m], A.add(n.sky, n.walls.g, n.road.m);
			},
			() => {
				for (let [t, n, i] of h) {
					let a = [];
					for (let e = 0; e < 3; e++) for (let t of n) (t[6] === void 0 || t[6] === e) && a.push([t[0] + e * r.L, ...t.slice(1)]);
					let o = nt(e, E, a, {
						...r.trees[t],
						wind: y.wind?.[t] ?? 1,
						...T !== void 0 && y.sun ? { turn: (y.skyTurn ?? 0) - T } : {}
					}, i, r.L * 3, -r.L - 34, r);
					A.add(o), N.push(o);
				}
			},
			() => {
				if (r.mist?.length) {
					let t = K(e, E, r.mist, r.L);
					A.add(t), N.push(t);
				}
				if (y.ground) {
					let t = tt(e, E, y.ground);
					A.add(t), N.push(t), i.push(t);
				}
				if (y.salt) {
					let t = J(e, E, y.salt, y.sun);
					A.add(t), N.push(t), i.push(t);
				}
				if (y.sea) {
					let t = q(e, E, y.sea, y.sun);
					A.add(t), N.push(t), i.push(t);
				}
				if (r.glow.length) {
					let t = et(e, E, r, y.glow ?? 1);
					A.add(t), N.push(t);
				}
				if (y.rain) for (let t of [at(e, y, S), ot(e, y)]) A.add(t), N.push(t), i.push(t);
			},
			() => {
				P.others = p ? sn(e, E, p, S ? y.lanesUsed.map((e) => [
					...e.slice(0, 3),
					Math.ceil(e[3] * .6),
					...e.slice(4)
				]) : y.lanesUsed, y, 2) : null, P.others && A.add(P.others.group);
			}
		]);
		let d = [b.compileAsync(A, x)];
		b.setRenderTarget(M), d.push(b.compileAsync(A, x)), b.setRenderTarget(null), await li(Promise.all(d).catch(() => {}), 4e3), v?.throwIfAborted();
		let m = x.clone(), _ = /* @__PURE__ */ new Set(), j = [];
		m.layers.set(9), m.updateMatrixWorld(!0), A.traverse((e) => {
			let t = e.isMesh && e.geometry.id + " " + e.material.id;
			t && !_.has(t) && (_.add(t), j.push(e));
		}), n.walls.move(0, x), n.walls.copies.forEach((e) => {
			e.visible = !0;
		}), await F(j.map((e) => () => {
			e.layers.enable(9), b.setRenderTarget(M), b.render(A, m), b.setRenderTarget(null), b.setScissorTest(!0), b.setScissor(0, 0, 1, 1), b.render(A, m), b.setScissorTest(!1), e.layers.disable(9);
		}));
		let I = (t) => () => {
			P.others && (P.others.group.visible = !1);
			for (let e of i) e.visible = e === n.road.m || !!e.material.uniforms.uDeep;
			e.uFog.value.w = 4e4;
			try {
				t();
			} finally {
				for (let e of i) e.visible = !0;
				P.others && (P.others.group.visible = !0), e.uFog.value.w = y.skyMax ?? 60;
			}
		}, L = new O(0, 1.1, 0);
		return await F([
			I(() => {
				P.env = C.fromScene(A, 0, .1, 1200, {
					size: 256,
					position: L
				});
			}),
			I(() => {
				P.crisp = t.site.capture(A, L, S ? 1024 : 2048);
			}),
			() => {
				y.strip && (P.others && (P.others.group.visible = !1), P.sides = lt(b, A, {
					sky: n.sky,
					walls: n.walls
				}, e, r, y.strip.high, i, y.strip.far), P.others && (P.others.group.visible = !0));
			}
		]), y.wet && (await t.wetReady(P.env.texture, M, w), v?.throwIfAborted()), M.dispose(), P;
	} catch (e) {
		throw P.close(), e;
	}
}
async function ia(e, { P: t, name: n, J: r, U: i, has: a, w: o, extra: s, only: c, others: l, env: u, crisp: d, sides: f, glow: p, close: m }) {
	let { gl: h, scene: g, cam: _, ctl: v, eye: y, body: b, parts: x, hinges: S, wheels: C, PASS: w, lite: E, base: D } = e;
	g.add(o.sky, o.walls.g, o.road.m, ...s, ...l ? [l.group] : []);
	let k = {
		env: g.environment,
		bg: g.background,
		exp: h.toneMappingExposure,
		turn: g.environmentRotation.y,
		speed: e.want.speed,
		near: _.near,
		far: _.far,
		max: v.maxDistance
	};
	e.floor.visible = !1, e.road.visible = !1, g.background = null, h.toneMappingExposure = t.exposure, g.environmentRotation.set(0, 0, 0), _.far = 1200, T.uSharp.value = d.texture, T.uSharpOn.value = 2, T.uSharpAt.value.set(0, 1, 1.1, E ? 1024 : 2048), T.uFloorR.value = 26, T.uLid.value = .8 / t.exposure, T.uFlake.value = t.night > .4 ? .35 : .8, g.environment = u.texture, g.environmentIntensity = t.env ?? 1;
	let A = t.wet ? st(h, g, i, E) : null;
	A && (o.road.u.uMirror.value = A.rt.texture, o.road.u.uMirrorM.value = A.M, o.road.u.uMirrorOn.value = 1);
	let j = null;
	t.sun && (j = ct(h, g, t.sun.dir, [
		o.sky,
		o.walls.g,
		o.road.m,
		...s,
		e.shadow,
		e.floor,
		...l ? [l.group] : []
	]), o.road.u.uShade.value = j.rt.depthTexture, o.road.u.uShadeM.value.copy(j.m)), f && (w.uStrip.value = f.texture, w.uStripBox.value.set(r.L, t.strip.high, -t.strip.left, t.strip.right), w.uLampRow.value.set(...t.lampRow ?? [
		8,
		32,
		0,
		0
	]), w.uLampTint.value.set(...t.lampTint ?? [
		0,
		0,
		0
	]), w.uPass.value = 1), e.want.speed = t.speeds[2], e.want.lamps = t.head ?? 0, e.now.speed < 1 && (e.now.speed = t.speeds[1] * .6);
	let M = 0, N = 1, P = 40 + r.L * 3, F = 0, I = 0, L = "follow", R = !0, te = 0, ne = 0, z = 0, B = !1, re = !1, V = 0, ie = 0, ae = 0, oe = -1, H = null, U = null, se = 0, ce = !1, W = new O(), le = new O(), G = ri(t), K = G.s, q = t.mine, J = null, ue = !1, de = 0, et = !1, tt = 0, nt = "", rt = -9, it = 0, at = !1, ot = 0, lt = 0, tn = (e) => {
		nt = e, rt = F;
	}, nn = (e, t) => {
		V !== e && (de = F), V = e, ue = !!t, et = !1;
	}, rn = {
		follow: t.follow,
		far: {
			at: [
				-10.6,
				3.35,
				t.follow.at[2] * .8
			],
			to: [
				3.4,
				.85,
				t.follow.to[2]
			],
			fov: 42
		},
		bonnet: {
			at: [
				.7,
				1.235,
				0
			],
			to: [
				9,
				.84,
				0
			],
			fov: 58,
			fix: 1
		},
		wheel: {
			at: [
				-.62,
				.5,
				1.6
			],
			to: [
				1.42,
				.36,
				.86
			],
			fov: 50,
			fix: 1
		},
		side: t.side ?? {
			at: [
				.4,
				.92,
				6.3
			],
			to: [
				.1,
				.72,
				0
			],
			fov: 38
		},
		front: {
			at: [
				6.4,
				1.05,
				2.3
			],
			to: [
				-.3,
				.74,
				-.1
			],
			fov: 36
		},
		top: t.above ?? {
			at: [
				-1.5,
				15.5,
				.01
			],
			to: [
				1.7,
				0,
				0
			],
			fov: 46
		},
		film: t.follow,
		look: {
			at: [
				4.9,
				1.3,
				-1
			],
			to: [
				-6,
				1,
				.3
			],
			fov: 48
		}
	}, an = [
		(e) => ({
			at: [
				5.4 - e * 1.2,
				.44 + e * .12,
				2.5 - e * 1.1
			],
			to: [
				.6,
				.62,
				0
			],
			fov: 34
		}),
		(e) => ({
			at: [
				-1.6 + e * 3.4,
				.62,
				3.7
			],
			to: [
				-.4 + e * 1.1,
				.6,
				0
			],
			fov: 40
		}),
		(e) => ({
			at: [
				-3.6 - e,
				.42,
				1.9 - e * .5
			],
			to: [
				.6,
				.66,
				.2
			],
			fov: 36
		}),
		(e) => ({
			at: [
				1.85,
				.62,
				2.05 - e * .3
			],
			to: [
				1.3 - e * .2,
				.42,
				.8
			],
			fov: 34
		}),
		(e) => ({
			at: [
				-8.5 + e * 3,
				6.5 - e * 2.4,
				3.2
			],
			to: [
				2.5,
				.3,
				0
			],
			fov: 38
		}),
		(e) => ({
			at: [
				3.4 - e * .4,
				.98 + e * .1,
				-1.9
			],
			to: [
				1.4,
				.74,
				-.3
			],
			fov: 34
		})
	], on = 4.2, { curve: sn, fill: cn } = ee(t, n, r.L * 3);
	cn(i.uWay.value, P);
	let ln = (e) => {
		let t = 99;
		for (let n = 0; n <= 80; n += 5) t = Math.min(t, Math.sqrt(e / Math.max(1e-5, 2 * Math.abs(sn(P + n))) + 2 * (e > 4 ? 5 : 1.5) * n));
		return t;
	}, un = !1, dn = (t) => {
		let n = rn[re && !B ? "look" : L], r = t;
		if (L === "film" && !re) {
			let e = Math.floor(F / on);
			n = an[e % an.length](F / on - e), e !== oe && (oe = e, r = !0);
		}
		let i = Math.max(1, 1.02 / _.aspect), a = n.fix ? 1 : L === "side" ? i * .92 : 1 + (i - 1) * .52;
		if (W.set(...n.at).sub(le.set(...n.to)).multiplyScalar(a).add(le), n.fix) W.y += Math.sin(F * 31) * .0011 * Math.min(1, e.now.speed / 12) + se * (Math.random() - .5) * .02;
		else {
			if ((L === "follow" || L === "far") && !re) {
				le.z += $(I * 46, -.75, .75);
				let e = Math.cos(ie), t = Math.sin(ie), n = W.x, r = W.z;
				W.x = n * e - r * t, W.z = n * t + r * e, W.z += ae, W.x -= $(K.own ? Q : 0, 0, 40) * .018;
			}
			W.y += Math.sin(F * .7) * .012;
		}
		let o = Math.min(88, n.fov * (1 + (i - 1) * (n.fix ? .42 : .3)) + (K.own && !n.fix ? $((e.now.speed - 12) * .22, 0, 6) : 0));
		if (r || n.fix || L === "film") _.position.copy(W), v.target.copy(le), _.fov = o;
		else {
			let e = 1 - Math.exp(-(K.own ? 6.5 : 2.6) * z);
			_.position.lerp(W, e), v.target.lerp(le, e), _.fov += (o - _.fov) * e;
		}
		_.updateProjectionMatrix();
	}, er = () => {
		at = !0, !B && L !== "bonnet" && (R = !1);
	}, tr = () => {
		at = !1, it = F;
	};
	v.addEventListener("start", er), v.addEventListener("end", tr), Object.assign(v, {
		minDistance: .2,
		maxDistance: 24,
		maxPolarAngle: 1.62,
		minPolarAngle: .05
	}), y.jump("outside"), dn(!0), v.update();
	let Y = {
		sum: 0,
		n: 0,
		good: 0,
		level: 0,
		wait: 8e3,
		was: 0,
		cap: !1,
		tried: !1
	}, nr = E ? .38 : .5, rr = (t) => {
		Y.level = t, Y.good = 0;
		for (let n of e.outer) t ? n.layers.disable(2) : n.layers.enable(2);
		e.share = [
			1,
			1,
			.84,
			.72,
			.62
		][t], A && (A.scale = nr * [
			1,
			1,
			.85,
			.72,
			.62
		][t]);
	}, ir = (e) => {
		if (Y.sum += e, Y.n++, Y.sum < 2e3) return;
		let t = Y.sum / Y.n;
		if (Y.sum = Y.n = 0, !Y.cap) {
			if (t > 20.5) {
				if (!Y.level) Y.was = t;
				else if (Y.level > 2 && t > Y.was * .93 && t > 30 && t < 36) return Y.cap = !0, rr(0);
				Y.tried &&= (Y.wait *= 2, !1), Y.level < 4 && rr(Y.level || A ? Y.level + 1 : 2);
			} else Y.level && (Y.good += 2e3, Y.good > Y.wait ? (rr(Y.level === 2 && !A ? 0 : Y.level - 1), Y.tried = !0) : Y.good > 6e3 && (Y.tried = !1));
		}
	}, ar = ut(h, g, i, o, E);
	w.uBack.value = ar.rt.texture, w.uBackM.value.copy(ar.M);
	let or = 0, X = null, cr = en(i, t);
	g.add(cr), s.push(cr);
	let lr = s.filter((e) => e.renderOrder === 7), ur = 0, Z = 900, Q = 0, ei = 0, ti = null, ni = 0, oi = {
		place: t,
		name: n,
		get gear() {
			return ur + 1;
		},
		get rpm() {
			return Z;
		},
		get sound() {
			return !!ti?.on;
		},
		listen(e) {
			return e && (ti ??= dr(n, t.sound ?? {}, D)), ti?.set(e), !!ti?.on;
		},
		get speed() {
			return e.now.speed * 3.6;
		},
		get view() {
			return L;
		},
		get level() {
			return Y.level;
		},
		get go() {
			return P;
		},
		set go(e) {
			P = e;
		},
		async look(t) {
			if (oe = -1, t === "driver" || t === "rear") {
				await Promise.all([e.fetchKit("cabin"), e.fetchKit("bay")]), B = !0, L = t, y.jump(t);
				return;
			}
			let n = B;
			B = !1, L = t, R = !0, n && (y.jump("outside"), Object.assign(v, {
				minDistance: .2,
				maxDistance: 24,
				maxPolarAngle: 1.62,
				minPolarAngle: .05,
				rotateSpeed: .7,
				enabled: !0
			})), _.near = t === "bonnet" || t === "wheel" ? .05 : .1, dn(!0);
		},
		pace(n) {
			K.own && (K.own = !1, G.give(), e.want.speed = $(e.now.speed, t.speeds[1], t.speeds.at(-1)));
			let r = t.speeds.reduce((n, r, i) => Math.abs(r - e.want.speed) < Math.abs(t.speeds[n] - e.want.speed) ? i : n, 0);
			return e.want.speed = t.speeds[$(r + n, 0, t.speeds.length - 1)], [e.want.speed > t.speeds[0], e.want.speed < t.speeds.at(-1)];
		},
		get own() {
			return K.own;
		},
		get others() {
			return l?.all;
		},
		get state() {
			return {
				...K,
				blink: V,
				back: re,
				says: F - rt < 1.6 ? nt : "",
				limit: t.limit,
				ran: ot,
				best: lt * 3.6,
				passed: l?.passed ?? 0,
				oncoming: !!q[K.lane]?.oncoming,
				waiting: !!J,
				lanes: q.length,
				lamps: e.want.lamps,
				high: ce,
				gap: H?.gap,
				lit: e.signal,
				reverse: e.now.speed < -.05
			};
		},
		press(t, n) {
			if (t === "wheel") {
				if (K.easy) return;
				G.inp.wheel = n, n !== null && G.take(e.now.speed);
			} else K.easy && (t === "left" || t === "right") ? n && this.change(t === "left" ? -1 : 1) : (G.inp[t] = n, n && G.take(e.now.speed));
		},
		mode(e) {
			J = null, ue && nn(0), G.mode(e);
		},
		change(t) {
			G.take(e.now.speed);
			let n = K.lane + t;
			return q[n] ? e.now.speed < 1.5 ? (tn("slow"), !1) : (J = {
				d: t,
				to: n,
				since: F
			}, nn(t, !0), !0) : (tn("edge"), !1);
		},
		flash() {
			tt = .85, l?.hear(K.y);
		},
		lookBack(e) {
			re !== e && (re = e, B ? (v.target.copy(_.position).add(W.set(e ? -.05 : .049, -.004, e ? -.012 : 0)), e || y.jump(L)) : (R = !0, dn(!0)));
		},
		signal(e) {
			return nn(V === e ? 0 : e), V;
		},
		lights() {
			let t = ce ? 0 : e.want.lamps > .1 ? 2 : 1;
			return ce = t === 2, e.want.lamps = +!!t, t;
		},
		horn(e) {
			e && !U ? (U = sr(D, {
				room: {
					city: .22,
					hills: .34,
					coast: .06,
					dubai: .08
				}[n] ?? .1,
				inside: y.inside
			}), l?.hear(K.y)) : !e && U && (U(), U = null);
		},
		step(n, a) {
			let c = e.now.speed;
			if (F += n, tt = Math.max(0, tt - n), v.touches.ONE = K.easy && !B ? null : 0, ot += K.own ? Math.abs(c) * n : 0, K.own && (lt = Math.max(lt, c)), J) {
				let e = l?.clear(q[J.to], c) ?? "";
				e ? F - J.since > (q[J.to].oncoming ? 15 : 6) ? (J = null, ue && nn(0)) : tn(e) : (K.lane = J.to, J = null);
			} else ue && Math.abs(K.y - q[K.lane].y) < .22 && Math.abs(K.vy) < .3 && nn(0);
			if (K.easy && K.own && !J && q[K.lane].oncoming && Math.abs(K.y - q[K.lane].y) < 2.4 && H?.speed < 0 && H.gap < Math.max(30, (c - H.speed) * 3.3)) {
				let e = K.lane && !q[K.lane - 1].oncoming ? -1 : 1;
				q[K.lane + e] && (J = {
					d: e,
					to: K.lane + e,
					since: F
				}, nn(e, !0), tn("back"));
			}
			K.easy || V !== 1 && V !== -1 || (K.steer * V > .1 ? et = !0 : et && K.steer * V < .03 && nn(0)), !R && !at && !B && K.own && c > 2 && F - it > 2.4 && (R = !0);
			let u = 2 * I * c * Math.abs(c), d = G.step(n, c, H, {
				calm: ln(2.3),
				most: ln(t.wet ? 4.6 : 6.2),
				lat: u
			});
			if (d === null) {
				let t = ln(2.1);
				un = c > t + .25, c > t && (c = e.now.speed = Math.max(t, c - 3.2 * n));
			} else un = !1;
			d !== null && (c = d, e.now.speed = e.want.speed = c);
			{
				let e = n ? (c - Q) / n : 0;
				Q = c, ei = ai(ei, K.own ? $(G.inp.gas * .95 + .05, 0, 1) : $(e / 2 + c * .008, 0, 1), 5, n), ni -= n;
				let t = Math.abs(c) * ii[ur], r = K.own ? G.inp.gas : 0;
				ni < 0 && (ur < 5 && t > (r > .5 ? 4900 : e > .4 ? 2500 : 1900) ? (ur++, ni = .55) : ur > 0 && t < (r > .5 ? 2700 : 1180) && Math.abs(c) * ii[ur - 1] < 5200 && (ur--, ni = .35)), Z = ai(Z, Math.min(6200, Math.max(850 + ei * (Math.abs(c) < 1 ? 1500 : 300), Math.abs(c) * ii[ur])), ni > .3 ? 11 : 7, n), se = K.edge, ti?.step(n, {
					rpm: Z,
					load: ni > .3 ? ei * .3 : ei,
					speed: Math.abs(c),
					inside: y.inside,
					squeal: K.squeal,
					edge: K.edge,
					blink: V,
					reverse: c < -.05
				}), b.rotation.z = ai(b.rotation.z, $(e, -8, 4) * .0034, K.own ? 5 : 3, n);
			}
			P += c * n, I = ai(I, sn(P), 6, n), i.uGo.value = P % (r.L * 3), i.uTime.value = F % 3600, i.uRun.value = P % 2e4, M += 2 * I * c * n * (t.ridge?.turn ?? 0), i.uTurned.value = M, N = ai(N, p(P), 9, n), g.environmentIntensity = (t.env ?? 1) * (1 + (t.pulse ?? .5) * (N - 1)), i.uSpeed.value = c, cn(i.uWay.value, P), w.uGoS.value = P % r.L, P < r.L && (P += r.L * 3);
			let m = K.yaw + K.slip;
			i.uMove.value.set(K.y, Math.cos(m), -Math.sin(m)), i.uSkyTurn.value = (t.skyTurn ?? 0) + m, g.environmentRotation.y = m, T.uSharpAt.value.x = m, f && w.uStripBox.value.set(r.L, t.strip.high, -Math.max(1.6, t.strip.left - K.y), Math.max(1.6, t.strip.right + K.y)), ie = ai(ie, $(-K.yaw * .75 - K.slip * .8 - 2 * I * Math.max(0, c) * .34, -.4, .4), 3.2, n), ae = ai(ae, K.own ? -K.steer * .25 : 0, 3, n), o.walls.move(P % (r.L * 3), _), H = l?.step(n, c, {
				bend: (e) => sn(P + e),
				me: K.y,
				manual: K.own,
				side: !B && Math.abs(_.position.z) > 2.2 ? _.position : null
			}) ?? null, cr.material.uniforms.uOn.value = y.inside ? 0 : e.now.lamps;
			let h = K.brake || !K.own && (un || e.want.speed < c - 1.2) ? 1 : 0, C = V && (F - de) * 1.45 % 1 < .5, D = tt > 0 && tt * 5 % 1 > .4;
			e.signal = {
				stop: h,
				left: C && V !== 1 ? 1 : 0,
				right: C && V !== -1 ? 1 : 0,
				back: +(c < -.05)
			}, cr.material.uniforms.uTurn.value.set(e.signal.left, e.signal.right, e.signal.back), cr.material.uniforms.uBrake.value = o.road.u.uBrake.value = 1 + h * 1.9, o.road.u.uHead.value = Math.max(e.now.lamps, +!!D) * (t.headPower ?? 1) * (ce || D ? 1.9 : 1), cr.dress(e.modern), D && (cr.material.uniforms.uOn.value = 1.6), o.road.u.uTail.value = Math.max(e.now.lamps, h * .8) * (t.tail ?? 1);
			let O = Math.atan(5.302 * I) * 1.6 + K.front + Math.sin(F * .9) * .0016 * Math.min(1, c / 6);
			for (let e of ["FR", "FL"]) x[e][0].rotation.y = -O;
			if (S.Steer) {
				let t = S.Steer;
				t.now = O * 13, e.turn("Steer");
			}
			if (te = ai(te, $(2 * I * c * c, -7, 7) * .0078, 3.5, n), b.rotation.x = -te - $(K.side, -6, 6) * .0052 + K.edge * (Math.random() - .5) * .006 + Math.sin(F * 5.1) * 7e-4 * Math.min(1, c / 8), b.rotation.z += Math.sin(F * 3.7) * 8e-5 * Math.min(1, c / 8), S.Wiper1 && t.rain) {
				ne = (ne + n * .62) % 1;
				let t = .5 - .5 * Math.cos(ne * 2 * Math.PI);
				S.Wiper1.now = t * 1.45, S.Wiper2.now = t * 1.35, e.turn("Wiper1"), e.turn("Wiper2");
			}
			if (y.inside && t.rain && !X && S.Wiper1) {
				let e;
				b.traverse((t) => {
					t.isMesh && /Windscreen_Clear/.test(t.name || t.parent.name) && (e = t);
				}), e && (X = dt(i, e, S), A && (X.material.uniforms.uWorld.value = A.rt.texture), e.add(X), s.push(X));
			}
			X && (X.visible = y.inside, X.material.uniforms.uWipe.value = ne), z = n, !B && R && !y.busy && dn(!1);
			for (let e of s) e.material.uniforms.uInside && (e.material.uniforms.uInside.value = +!!y.inside);
			let k = e.kit();
			if (k && t.sweep) {
				let [e, n] = t.sweep, r = ((n - P) % e + e) % e, i = r > e / 2 ? r - e : r;
				k.U.uSweep.value.set(i + .2, .42, t.lampAt ?? 0, .55), k.U.uSweepColor.value.setRGB(1, .7, .42);
			}
			let j = B && or++ % (E ? 3 : 2) == 0;
			A && !j && A.render(_), w.uBackOn.value = +!!B, j && ar.render(X ? [...lr, X] : lr, o.road.u), !document.hidden && F > 2 && ir(n * 1e3);
		},
		stop() {
			if (ti?.close(), U?.(), U = null, e.signal = null, w.uStripBox.value.z = -5, v.removeEventListener("start", er), v.removeEventListener("end", tr), v.touches.ONE = 0, m(), A?.close(), j?.rt.dispose(), T.uLid.value = 1e4, w.uPass.value = 0, w.uBackOn.value = 0, w.uBack.value = null, ar.close(), X?.removeFromParent(), w.uStrip.value = null, Y.level) {
				for (let t of e.outer) t.layers.enable(2);
				e.share = 1;
			}
			for (let e of ["FR", "FL"]) x[e][0].rotation.y = 0;
			for (let t of [
				"Steer",
				"Wiper1",
				"Wiper2"
			]) S[t] && (S[t].now = 0, e.turn(t));
			b.rotation.set(0, 0, 0);
			let t = e.kit();
			t && (t.U.uSweep.value.w = 0), g.environment = k.env, g.environmentIntensity = 1, g.background = k.bg, h.toneMappingExposure = k.exp, g.environmentRotation.y = k.turn, e.want.speed = 0, e.now.speed = 0, _.far = k.far, _.near = k.near, e.floor.visible = !0, y.jump("outside"), e.floor.visible = !e.site.room.visible, e.homeAgain();
		}
	};
	return await li(h.compileAsync(g, _).catch(() => {}), 4e3), oi;
}
export { ae as PLACES, ea as ahead, na as bring, ra as build, ia as start };
