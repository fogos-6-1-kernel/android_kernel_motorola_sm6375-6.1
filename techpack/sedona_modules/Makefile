# SPDX-License-Identifier: Apache-2.0
# Unified Kbuild driver orchestrator for Motorola SM6375 Linux 6.1 out-of-tree modules.
# Recipes based on Motorola-Sedona61/kernel_build by TheImposter65.

MAKEOVERRIDES :=

MOD_DIR := $(patsubst %/,%,$(dir $(abspath $(lastword $(MAKEFILE_LIST)))))
KERNEL_SRC ?= $(abspath $(MOD_DIR)/../..)
O ?= $(KERNEL_SRC)/out
ARCH ?= arm64
EXT_OUT := $(abspath $(O))/sedona_ext
TP := $(abspath $(KERNEL_SRC))/techpack
MMI := $(TP)/motorola-kernel-modules
PERIPHERALS := $(MMI)/legacy/fogos

WARN := -Wno-error=format -Wno-error=missing-prototypes -Wno-error=enum-compare

KBUILD_COMMON = $(MAKE) -C $(KERNEL_SRC) O=$(abspath $(O)) ARCH=$(ARCH) \
	$(if $(CLANG_TRIPLE),CLANG_TRIPLE=$(CLANG_TRIPLE)) \
	LLVM=1 LLVM_IAS=1 \
	$(if $(CC),CC="$(CC)") $(if $(LD),LD="$(LD)") \
	$(if $(HOSTCFLAGS),HOSTCFLAGS="$(HOSTCFLAGS)") \
	$(if $(HOSTLDFLAGS),HOSTLDFLAGS="$(HOSTLDFLAGS)") \
	$(if $(PAHOLE),PAHOLE="$(PAHOLE)") \
	$(if $(LEX),LEX="$(LEX)") $(if $(YACC),YACC="$(YACC)") $(if $(M4),M4="$(M4)") \
	$(if $(DTC_EXT),DTC_EXT="$(DTC_EXT)") \
	LOCALVERSION=

DATAIPA_BUILD := $(EXT_OUT)/dataipa-build
MMI_TOP := $(EXT_OUT)/mmi-top
QCACLD_CFG := $(EXT_OUT)/qcacld-config

MMI_DRIVERS := \
	moto_binder \
	moto_mmap_fault \
	power/wakeup_sources \
	moto_f_usbnet \
	moto_netopt/con_dfpar

DATARMNET_EXT_MODS := offload shs perf perf_tether wlan

ALL_MOD_DIRS := \
	$(PERIPHERALS) \
	$(TP)/graphics \
	$(TP)/display \
	$(TP)/securemsm \
	$(TP)/dsp \
	$(TP)/mmrm/driver \
	$(TP)/video \
	$(TP)/bt \
	$(TP)/wlan/platform \
	$(TP)/wlan/qcacld-3.0 \
	$(TP)/datarmnet-ext/mem \
	$(DATAIPA_BUILD) \
	$(TP)/datarmnet/core \
	$(addprefix $(TP)/datarmnet-ext/,$(DATARMNET_EXT_MODS)) \
	$(addprefix $(MMI)/drivers/,$(MMI_DRIVERS)) \
	$(TP)/camera \
	$(MMI)/drivers/media/platform/msm/camera/cam_sensor_module/cam_cci

.PHONY: all modules modules_install clean

all: modules

modules:
	@mkdir -p $(EXT_OUT) $(DATAIPA_BUILD) $(MMI_TOP)/motorola/kernel $(MMI_TOP)/kernel_platform $(QCACLD_CFG)
	+$(KBUILD_COMMON) M=$(PERIPHERALS) KERNEL_SRC=$(KERNEL_SRC) \
		CONFIG_INPUT_TOUCHSCREEN_MMI=y CONFIG_ILITEK_ESD=y \
		CONFIG_INPUT_ILI_ENABLE_DOUBLE_TAP=y \
		CONFIG_INPUT_ILI_SET_TOUCH_STATE=y \
		CONFIG_INPUT_CHIPONE_0FLASH_MMI_ENABLE_DOUBLE_TAP=y \
		CONFIG_INPUT_CHIPONE_0FLASH_MMI_NOTIFY_TOUCH_STATE=y \
		CONFIG_BOARD_USES_DOUBLE_TAP_CTRL=y \
		CONFIG_INPUT_MISC_FPC1020_SAVE_TO_CLASS_DEVICE=y \
		KBUILD_EXTRA_SYMBOLS= modules
	+$(KBUILD_COMMON) M=$(TP)/graphics KGSL_PATH=$(TP)/graphics KERNEL_SRC=$(KERNEL_SRC) \
		CONFIG_QCOM_KGSL=m KBUILD_EXTRA_SYMBOLS= modules
	+$(KBUILD_COMMON) M=$(TP)/display DISPLAY_ROOT=$(TP)/display KERNEL_SRC=$(KERNEL_SRC) \
		CONFIG_DRM_MSM=m KBUILD_EXTRA_SYMBOLS= modules
	+$(KBUILD_COMMON) M=$(TP)/securemsm \
		KCFLAGS="-DSMCINVOKE_TRACE_INCLUDE_PATH=$(TP)/securemsm/smcinvoke/compat" \
		SSG_MODULE_ROOT=$(TP)/securemsm KERNEL_SRC=$(KERNEL_SRC) KBUILD_EXTRA_SYMBOLS= modules
	+$(KBUILD_COMMON) M=$(TP)/dsp \
		KCFLAGS="-DDSP_TRACE_INCLUDE_PATH=$(TP)/dsp/dsp" \
		DSP_ROOT=$(TP)/dsp KERNEL_SRC=$(KERNEL_SRC) KBUILD_EXTRA_SYMBOLS= modules
	+$(KBUILD_COMMON) M=$(TP)/mmrm/driver \
		KCFLAGS="$(WARN) -include $(TP)/mmrm/config/waipiommrmconf.h" \
		MMRM_ROOT=$(TP)/mmrm CONFIG_MSM_MMRM=y KBUILD_EXTRA_SYMBOLS= modules
	+$(KBUILD_COMMON) M=$(TP)/video \
		KCFLAGS="$(WARN)" VIDEO_ROOT=$(TP)/video \
		KBUILD_EXTRA_SYMBOLS=$(TP)/mmrm/driver/Module.symvers modules
	+$(KBUILD_COMMON) M=$(TP)/bt \
		KCFLAGS="$(WARN)" BT_ROOT=$(TP)/bt \
		CONFIG_MSM_BT_POWER=m CONFIG_BTFM_SLIM=m KBUILD_EXTRA_SYMBOLS= modules
	+$(KBUILD_COMMON) M=$(TP)/wlan/platform \
		KCFLAGS="$(WARN)" WLAN_PLATFORM_ROOT=$(TP)/wlan/platform \
		CONFIG_CNSS_OUT_OF_TREE=y CONFIG_ICNSS2=m CONFIG_ICNSS2_QMI=y \
		CONFIG_CNSS_QMI_SVC=m CONFIG_CNSS_UTILS=m CONFIG_CNSS_GENL=m \
		CONFIG_WCNSS_MEM_PRE_ALLOC=m KBUILD_EXTRA_SYMBOLS= modules
	python3 $(MOD_DIR)/wlan_config.py $(TP)/wlan/qcacld-3.0 $(KERNEL_SRC) $(QCACLD_CFG)
	+$(KBUILD_COMMON) M=$(TP)/wlan/qcacld-3.0 \
		KCFLAGS="$(WARN) -Wno-macro-redefined -D__ANDROID_COMMON_KERNEL__ -include $(QCACLD_CFG)/autoconf.h -include $(TP)/wlan/qcacld-3.0/configs/config_to_feature.h -include $(QCACLD_CFG)/grep_defines.h" \
		WLAN_ROOT=$(TP)/wlan/qcacld-3.0 MODNAME=wlan WLAN_PROFILE=blair_gki_wlan \
		WLAN_CFG_OVERRIDE="$$(cat $(QCACLD_CFG)/overrides.txt)" \
		CONFIG_QCA_CLD_WLAN=m CONFIG_QCA_WIFI_ISOC=0 CONFIG_QCA_WIFI_2_0=1 \
		CONFIG_CNSS_OUT_OF_TREE=y CONFIG_REMOVE_PKT_LOG=n QCA_WIFI_FTM_NL80211=y \
		BUILD_DIAG_VERSION=y CONFIG_FEATURE_BLACKLIST_MGR=n CONFIG_MPC_UT_FRAMEWORK=n \
		KBUILD_EXTRA_SYMBOLS=$(TP)/wlan/platform/Module.symvers modules
	+$(KBUILD_COMMON) M=$(TP)/datarmnet-ext/mem CONFIG_RMNET_MEM=m KBUILD_EXTRA_SYMBOLS= modules
	cp -f $(MOD_DIR)/dataipa.mk $(DATAIPA_BUILD)/Kbuild
	ln -sfn $(TP)/dataipa/drivers/platform/msm/gsi $(DATAIPA_BUILD)/gsi
	ln -sfn $(TP)/dataipa/drivers/platform/msm/ipa $(DATAIPA_BUILD)/ipa
	+$(KBUILD_COMMON) M=$(DATAIPA_BUILD) KCFLAGS="$(WARN)" \
		DATAIPA_ROOT=$(TP)/dataipa RMNET_MEM_ROOT=$(TP)/datarmnet-ext/mem \
		CONFIG_GSI=m CONFIG_IPA_CLIENTS_MANAGER=m CONFIG_IPA_WDI_UNIFIED_API=y \
		CONFIG_RMNET_IPA3=y CONFIG_RNDIS_IPA=m CONFIG_IPA3_REGDUMP=y \
		CONFIG_IPA3_REGDUMP_IPA_5_5=y \
		KBUILD_EXTRA_SYMBOLS=$(TP)/datarmnet-ext/mem/Module.symvers modules
	+$(KBUILD_COMMON) M=$(TP)/datarmnet/core \
		KCFLAGS="$(WARN) -I$(TP)/dataipa/drivers/platform/msm/include -I$(TP)/dataipa/drivers/platform/msm/include/uapi -I$(TP)/datarmnet-ext/mem -DRMNET_TRACE_INCLUDE_PATH=$(TP)/datarmnet/core -DCONFIG_RMNET_LA_PLATFORM=1" \
		KBUILD_EXTRA_SYMBOLS="$(DATAIPA_BUILD)/Module.symvers $(TP)/datarmnet-ext/mem/Module.symvers" modules
	+for ext in $(DATARMNET_EXT_MODS); do \
		$(KBUILD_COMMON) M=$(TP)/datarmnet-ext/$$ext \
			KCFLAGS="$(WARN) -I$(TP)/dataipa/drivers/platform/msm/include -I$(TP)/datarmnet-ext/mem -DCONFIG_RMNET_LA_PLATFORM=1" \
			RMNET_CORE_INC_DIR=$(TP)/datarmnet/core \
			KBUILD_EXTRA_SYMBOLS="$(TP)/datarmnet/core/Module.symvers $(DATAIPA_BUILD)/Module.symvers" modules || exit $$?; \
	done
	ln -sfn $(MMI) $(MMI_TOP)/motorola/kernel/modules
	ln -sfn $(KERNEL_SRC) $(MMI_TOP)/kernel_platform/common
	+for drv in $(MMI_DRIVERS); do \
		$(KBUILD_COMMON) M=$(MMI)/drivers/$$drv KCFLAGS="$(WARN)" \
			ANDROID_BUILD_TOP=$(MMI_TOP) KBUILD_EXTRA_SYMBOLS= modules || exit $$?; \
	done
	+$(MAKE) -C $(TP)/camera cam_generated_h
	+$(KBUILD_COMMON) M=$(TP)/camera \
		KCFLAGS="$(WARN) -DCONFIG_CAM_SENSOR_LEGACY_PROBE_RESERVED=1 -DCONFIG_CAMERA_FLASH_IIC_COMPATIBLE=1 -DCONFIG_MOT_SENSOR_PRE_POWERUP=1" \
		CAMERA_KERNEL_ROOT=$(TP)/camera KERNEL_ROOT=$(KERNEL_SRC) MODNAME=camera \
		KBUILD_EXTRA_SYMBOLS= modules
	+@CAM_INCS=$$(python3 -c 'from pathlib import Path; print(" ".join("-I"+p for p in sorted({str(h.parent) for h in Path("$(TP)/camera").rglob("*.h")})))'); \
	$(KBUILD_COMMON) M=$(MMI)/drivers/media/platform/msm/camera/cam_sensor_module/cam_cci \
		KCFLAGS="$(WARN) -DCONFIG_CAM_SENSOR_LEGACY_PROBE_RESERVED=1 -DCONFIG_CAMERA_FLASH_IIC_COMPATIBLE=1 -DCONFIG_MOT_SENSOR_PRE_POWERUP=1 $$CAM_INCS -I$(TP)/camera/include/uapi -I$(TP)/camera/include/uapi/camera -DCONFIG_SPECTRA_ISP=1 -DCONFIG_SPECTRA_TFE=1 -DCONFIG_SPECTRA_OPE=1 -DCONFIG_SPECTRA_SENSOR=1" \
		ANDROID_BUILD_TOP=$(MMI_TOP) KERNEL_CAMERA_DRIVER_PATH=$(TP)/camera/drivers \
		KBUILD_EXTRA_SYMBOLS=$(TP)/camera/Module.symvers modules

modules_install:
	+@for dir in $(ALL_MOD_DIRS); do \
		$(KBUILD_COMMON) M=$$dir \
			INSTALL_MOD_PATH=$(INSTALL_MOD_PATH) \
			$(if $(INSTALL_MOD_STRIP),INSTALL_MOD_STRIP=$(INSTALL_MOD_STRIP)) \
			INSTALL_MOD_DIR=extra modules_install || exit $$?; \
	done
	python3 $(MOD_DIR)/sign_protected.py --kout $(abspath $(O)) --mod-dir $(INSTALL_MOD_PATH)/lib/modules

clean:
	+@for dir in $(ALL_MOD_DIRS); do \
		if [ -d "$$dir" ]; then $(KBUILD_COMMON) M=$$dir clean || true; fi; \
	done
	rm -rf $(EXT_OUT) $(TP)/camera/cam_generated_h
