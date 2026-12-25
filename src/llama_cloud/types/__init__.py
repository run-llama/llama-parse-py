# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from . import (
    form,
    pipeline,
    list_item,
    retriever,
    form_field,
    form_table,
    footer_item,
    header_item,
    form_section,
    form_list_item,
    metadata_filters,
    pipeline_list_item,
    retriever_pipeline,
    parsing_get_response,
    form_table_cell_items,
    preset_retrieval_params,
    pipeline_retrieve_response,
    parsing_get_completion_response,
)
from .. import _compat
from .form import Form as Form
from .b_box import BBox as BBox
from .shared import (
    CloudS3DataSource as CloudS3DataSource,
    CloudBoxDataSource as CloudBoxDataSource,
    CloudJiraDataSource as CloudJiraDataSource,
    CloudSlackDataSource as CloudSlackDataSource,
    PgVectorHnswSettings as PgVectorHnswSettings,
    CloudJiraDataSourceV2 as CloudJiraDataSourceV2,
    FailureHandlingConfig as FailureHandlingConfig,
    CloudMilvusVectorStore as CloudMilvusVectorStore,
    CloudQdrantVectorStore as CloudQdrantVectorStore,
    CloudAstraDBVectorStore as CloudAstraDBVectorStore,
    CloudOneDriveDataSource as CloudOneDriveDataSource,
    CloudPineconeVectorStore as CloudPineconeVectorStore,
    CloudPostgresVectorStore as CloudPostgresVectorStore,
    CloudConfluenceDataSource as CloudConfluenceDataSource,
    CloudNotionPageDataSource as CloudNotionPageDataSource,
    CloudSharepointDataSource as CloudSharepointDataSource,
    CloudGoogleDriveDataSource as CloudGoogleDriveDataSource,
    CloudAzStorageBlobDataSource as CloudAzStorageBlobDataSource,
    CloudAzureAISearchVectorStore as CloudAzureAISearchVectorStore,
    CloudMongoDBAtlasVectorSearch as CloudMongoDBAtlasVectorSearch,
)
from .project import Project as Project
from .pipeline import Pipeline as Pipeline
from .code_item import CodeItem as CodeItem
from .data_sink import DataSink as DataSink
from .form_text import FormText as FormText
from .link_item import LinkItem as LinkItem
from .list_item import ListItem as ListItem
from .retriever import Retriever as Retriever
from .text_item import TextItem as TextItem
from .form_field import FormField as FormField
from .form_table import FormTable as FormTable
from .image_item import ImageItem as ImageItem
from .table_item import TableItem as TableItem
from .data_source import DataSource as DataSource
from .footer_item import FooterItem as FooterItem
from .header_item import HeaderItem as HeaderItem
from .status_enum import StatusEnum as StatusEnum
from .form_section import FormSection as FormSection
from .heading_item import HeadingItem as HeadingItem
from .message_role import MessageRole as MessageRole
from .parsing_mode import ParsingMode as ParsingMode
from .extract_agent import ExtractAgent as ExtractAgent
from .pipeline_type import PipelineType as PipelineType
from .presigned_url import PresignedURL as PresignedURL
from .extract_v2_job import ExtractV2Job as ExtractV2Job
from .fail_page_mode import FailPageMode as FailPageMode
from .form_list_item import FormListItem as FormListItem
from .retrieval_mode import RetrievalMode as RetrievalMode
from .classify_result import ClassifyResult as ClassifyResult
from .role_definition import RoleDefinition as RoleDefinition
from .batch_get_params import BatchGetParams as BatchGetParams
from .chat_list_params import ChatListParams as ChatListParams
from .cohere_embedding import CohereEmbedding as CohereEmbedding
from .file_list_params import FileListParams as FileListParams
from .gemini_embedding import GeminiEmbedding as GeminiEmbedding
from .index_get_params import IndexGetParams as IndexGetParams
from .metadata_filters import MetadataFilters as MetadataFilters
from .openai_embedding import OpenAIEmbedding as OpenAIEmbedding
from .split_get_params import SplitGetParams as SplitGetParams
from .batch_list_params import BatchListParams as BatchListParams
from .bedrock_embedding import BedrockEmbedding as BedrockEmbedding
from .extract_job_usage import ExtractJobUsage as ExtractJobUsage
from .file_query_params import FileQueryParams as FileQueryParams
from .index_list_params import IndexListParams as IndexListParams
from .index_sync_params import IndexSyncParams as IndexSyncParams
from .parsing_languages import ParsingLanguages as ParsingLanguages
from .split_list_params import SplitListParams as SplitListParams
from .batch_get_response import BatchGetResponse as BatchGetResponse
from .chat_create_params import ChatCreateParams as ChatCreateParams
from .chat_delete_params import ChatDeleteParams as ChatDeleteParams
from .chat_list_response import ChatListResponse as ChatListResponse
from .chat_stream_params import ChatStreamParams as ChatStreamParams
from .extract_get_params import ExtractGetParams as ExtractGetParams
from .file_create_params import FileCreateParams as FileCreateParams
from .file_delete_params import FileDeleteParams as FileDeleteParams
from .file_list_response import FileListResponse as FileListResponse
from .index_get_response import IndexGetResponse as IndexGetResponse
from .parsing_get_params import ParsingGetParams as ParsingGetParams
from .pipeline_list_item import PipelineListItem as PipelineListItem
from .project_get_params import ProjectGetParams as ProjectGetParams
from .retriever_pipeline import RetrieverPipeline as RetrieverPipeline
from .role_list_response import RoleListResponse as RoleListResponse
from .split_get_response import SplitGetResponse as SplitGetResponse
from .untyped_parameters import UntypedParameters as UntypedParameters
from .batch_cancel_params import BatchCancelParams as BatchCancelParams
from .batch_create_params import BatchCreateParams as BatchCreateParams
from .batch_list_response import BatchListResponse as BatchListResponse
from .classify_get_params import ClassifyGetParams as ClassifyGetParams
from .extract_list_params import ExtractListParams as ExtractListParams
from .file_content_params import FileContentParams as FileContentParams
from .file_query_response import FileQueryResponse as FileQueryResponse
from .form_list_text_item import FormListTextItem as FormListTextItem
from .index_create_params import IndexCreateParams as IndexCreateParams
from .index_delete_params import IndexDeleteParams as IndexDeleteParams
from .index_list_response import IndexListResponse as IndexListResponse
from .parse_v2_parameters import ParseV2Parameters as ParseV2Parameters
from .parsing_list_params import ParsingListParams as ParsingListParams
from .pipeline_get_params import PipelineGetParams as PipelineGetParams
from .project_list_params import ProjectListParams as ProjectListParams
from .sparse_model_config import SparseModelConfig as SparseModelConfig
from .split_cancel_params import SplitCancelParams as SplitCancelParams
from .split_create_params import SplitCreateParams as SplitCreateParams
from .split_delete_params import SplitDeleteParams as SplitDeleteParams
from .split_list_response import SplitListResponse as SplitListResponse
from .split_v1_parameters import SplitV1Parameters as SplitV1Parameters
from .chat_create_response import ChatCreateResponse as ChatCreateResponse
from .chat_retrieve_params import ChatRetrieveParams as ChatRetrieveParams
from .classify_list_params import ClassifyListParams as ClassifyListParams
from .configuration_create import ConfigurationCreate as ConfigurationCreate
from .data_sink_get_params import DataSinkGetParams as DataSinkGetParams
from .extract_job_metadata import ExtractJobMetadata as ExtractJobMetadata
from .file_create_response import FileCreateResponse as FileCreateResponse
from .file_retrieve_params import FileRetrieveParams as FileRetrieveParams
from .parsing_get_response import ParsingGetResponse as ParsingGetResponse
from .pipeline_list_params import PipelineListParams as PipelineListParams
from .re_rank_config_param import ReRankConfigParam as ReRankConfigParam
from .retriever_get_params import RetrieverGetParams as RetrieverGetParams
from .auto_transform_config import AutoTransformConfig as AutoTransformConfig
from .batch_cancel_response import BatchCancelResponse as BatchCancelResponse
from .batch_create_response import BatchCreateResponse as BatchCreateResponse
from .classify_get_response import ClassifyGetResponse as ClassifyGetResponse
from .data_sink_list_params import DataSinkListParams as DataSinkListParams
from .extract_cancel_params import ExtractCancelParams as ExtractCancelParams
from .extract_configuration import ExtractConfiguration as ExtractConfiguration
from .extract_create_params import ExtractCreateParams as ExtractCreateParams
from .extract_delete_params import ExtractDeleteParams as ExtractDeleteParams
from .extract_v2_parameters import ExtractV2Parameters as ExtractV2Parameters
from .form_table_cell_items import FormTableCellItems as FormTableCellItems
from .index_create_response import IndexCreateResponse as IndexCreateResponse
from .parsing_cancel_params import ParsingCancelParams as ParsingCancelParams
from .parsing_create_params import ParsingCreateParams as ParsingCreateParams
from .parsing_delete_params import ParsingDeleteParams as ParsingDeleteParams
from .parsing_list_response import ParsingListResponse as ParsingListResponse
from .project_list_response import ProjectListResponse as ProjectListResponse
from .retrieval_find_params import RetrievalFindParams as RetrievalFindParams
from .retrieval_grep_params import RetrievalGrepParams as RetrievalGrepParams
from .retrieval_read_params import RetrievalReadParams as RetrievalReadParams
from .retriever_list_params import RetrieverListParams as RetrieverListParams
from .split_cancel_response import SplitCancelResponse as SplitCancelResponse
from .split_create_response import SplitCreateResponse as SplitCreateResponse
from .v2_project_get_params import V2ProjectGetParams as V2ProjectGetParams
from .vertex_text_embedding import VertexTextEmbedding as VertexTextEmbedding
from .azure_openai_embedding import AzureOpenAIEmbedding as AzureOpenAIEmbedding
from .chat_retrieve_response import ChatRetrieveResponse as ChatRetrieveResponse
from .classify_cancel_params import ClassifyCancelParams as ClassifyCancelParams
from .classify_configuration import ClassifyConfiguration as ClassifyConfiguration
from .classify_create_params import ClassifyCreateParams as ClassifyCreateParams
from .classify_delete_params import ClassifyDeleteParams as ClassifyDeleteParams
from .classify_list_response import ClassifyListResponse as ClassifyListResponse
from .classify_v2_parameters import ClassifyV2Parameters as ClassifyV2Parameters
from .cohere_embedding_param import CohereEmbeddingParam as CohereEmbeddingParam
from .configuration_response import ConfigurationResponse as ConfigurationResponse
from .data_sink_create_param import DataSinkCreateParam as DataSinkCreateParam
from .data_source_get_params import DataSourceGetParams as DataSourceGetParams
from .file_retrieve_response import FileRetrieveResponse as FileRetrieveResponse
from .gemini_embedding_param import GeminiEmbeddingParam as GeminiEmbeddingParam
from .llama_parse_parameters import LlamaParseParameters as LlamaParseParameters
from .metadata_filters_param import MetadataFiltersParam as MetadataFiltersParam
from .openai_embedding_param import OpenAIEmbeddingParam as OpenAIEmbeddingParam
from .pipeline_create_params import PipelineCreateParams as PipelineCreateParams
from .pipeline_delete_params import PipelineDeleteParams as PipelineDeleteParams
from .pipeline_list_response import PipelineListResponse as PipelineListResponse
from .pipeline_update_params import PipelineUpdateParams as PipelineUpdateParams
from .pipeline_upsert_params import PipelineUpsertParams as PipelineUpsertParams
from .v2_project_list_params import V2ProjectListParams as V2ProjectListParams
from .bedrock_embedding_param import BedrockEmbeddingParam as BedrockEmbeddingParam
from .chat_get_summary_params import ChatGetSummaryParams as ChatGetSummaryParams
from .cohere_embedding_config import CohereEmbeddingConfig as CohereEmbeddingConfig
from .data_sink_create_params import DataSinkCreateParams as DataSinkCreateParams
from .data_sink_delete_params import DataSinkDeleteParams as DataSinkDeleteParams
from .data_sink_list_response import DataSinkListResponse as DataSinkListResponse
from .data_sink_update_params import DataSinkUpdateParams as DataSinkUpdateParams
from .data_source_list_params import DataSourceListParams as DataSourceListParams
from .gemini_embedding_config import GeminiEmbeddingConfig as GeminiEmbeddingConfig
from .openai_embedding_config import OpenAIEmbeddingConfig as OpenAIEmbeddingConfig
from .parsing_cancel_response import ParsingCancelResponse as ParsingCancelResponse
from .parsing_create_response import ParsingCreateResponse as ParsingCreateResponse
from .parsing_delete_response import ParsingDeleteResponse as ParsingDeleteResponse
from .preset_retrieval_params import PresetRetrievalParams as PresetRetrievalParams
from .retrieval_find_response import RetrievalFindResponse as RetrievalFindResponse
from .retrieval_grep_response import RetrievalGrepResponse as RetrievalGrepResponse
from .retrieval_read_response import RetrievalReadResponse as RetrievalReadResponse
from .retriever_create_params import RetrieverCreateParams as RetrieverCreateParams
from .retriever_delete_params import RetrieverDeleteParams as RetrieverDeleteParams
from .retriever_list_response import RetrieverListResponse as RetrieverListResponse
from .retriever_search_params import RetrieverSearchParams as RetrieverSearchParams
from .retriever_update_params import RetrieverUpdateParams as RetrieverUpdateParams
from .retriever_upsert_params import RetrieverUpsertParams as RetrieverUpsertParams
from .v2_project_get_response import V2ProjectGetResponse as V2ProjectGetResponse
from .webhook_config_response import WebhookConfigResponse as WebhookConfigResponse
from .bedrock_embedding_config import BedrockEmbeddingConfig as BedrockEmbeddingConfig
from .classify_cancel_response import ClassifyCancelResponse as ClassifyCancelResponse
from .classify_create_response import ClassifyCreateResponse as ClassifyCreateResponse
from .classify_delete_response import ClassifyDeleteResponse as ClassifyDeleteResponse
from .composite_retrieval_mode import CompositeRetrievalMode as CompositeRetrievalMode
from .extracted_field_metadata import ExtractedFieldMetadata as ExtractedFieldMetadata
from .index_cancel_sync_params import IndexCancelSyncParams as IndexCancelSyncParams
from .pipeline_metadata_config import PipelineMetadataConfig as PipelineMetadataConfig
from .pipeline_retrieve_params import PipelineRetrieveParams as PipelineRetrieveParams
from .retriever_pipeline_param import RetrieverPipelineParam as RetrieverPipelineParam
from .untyped_parameters_param import UntypedParametersParam as UntypedParametersParam
from .v2_project_list_response import V2ProjectListResponse as V2ProjectListResponse
from .chat_get_summary_response import ChatGetSummaryResponse as ChatGetSummaryResponse
from .configuration_list_params import ConfigurationListParams as ConfigurationListParams
from .data_source_create_params import DataSourceCreateParams as DataSourceCreateParams
from .data_source_delete_params import DataSourceDeleteParams as DataSourceDeleteParams
from .data_source_list_response import DataSourceListResponse as DataSourceListResponse
from .data_source_update_params import DataSourceUpdateParams as DataSourceUpdateParams
from .parse_v2_parameters_param import ParseV2ParametersParam as ParseV2ParametersParam
from .retrieval_retrieve_params import RetrievalRetrieveParams as RetrievalRetrieveParams
from .sparse_model_config_param import SparseModelConfigParam as SparseModelConfigParam
from .split_v1_parameters_param import SplitV1ParametersParam as SplitV1ParametersParam
from .composite_retrieval_result import CompositeRetrievalResult as CompositeRetrievalResult
from .pipeline_get_status_params import PipelineGetStatusParams as PipelineGetStatusParams
from .pipeline_retrieve_response import PipelineRetrieveResponse as PipelineRetrieveResponse
from .vertex_ai_embedding_config import VertexAIEmbeddingConfig as VertexAIEmbeddingConfig
from .webhook_config_list_params import WebhookConfigListParams as WebhookConfigListParams
from .auto_transform_config_param import AutoTransformConfigParam as AutoTransformConfigParam
from .configuration_create_params import ConfigurationCreateParams as ConfigurationCreateParams
from .configuration_delete_params import ConfigurationDeleteParams as ConfigurationDeleteParams
from .configuration_update_params import ConfigurationUpdateParams as ConfigurationUpdateParams
from .extract_configuration_param import ExtractConfigurationParam as ExtractConfigurationParam
from .extract_v2_parameters_param import ExtractV2ParametersParam as ExtractV2ParametersParam
from .page_figure_node_with_score import PageFigureNodeWithScore as PageFigureNodeWithScore
from .retrieval_retrieve_response import RetrievalRetrieveResponse as RetrievalRetrieveResponse
from .split_get_completion_params import SplitGetCompletionParams as SplitGetCompletionParams
from .vertex_text_embedding_param import VertexTextEmbeddingParam as VertexTextEmbeddingParam
from .azure_openai_embedding_param import AzureOpenAIEmbeddingParam as AzureOpenAIEmbeddingParam
from .classify_configuration_param import ClassifyConfigurationParam as ClassifyConfigurationParam
from .classify_v2_parameters_param import ClassifyV2ParametersParam as ClassifyV2ParametersParam
from .extraction_agent_list_params import ExtractionAgentListParams as ExtractionAgentListParams
from .llama_parse_parameters_param import LlamaParseParametersParam as LlamaParseParametersParam
from .webhook_config_create_params import WebhookConfigCreateParams as WebhookConfigCreateParams
from .webhook_config_delete_params import WebhookConfigDeleteParams as WebhookConfigDeleteParams
from .webhook_config_list_response import WebhookConfigListResponse as WebhookConfigListResponse
from .webhook_config_update_params import WebhookConfigUpdateParams as WebhookConfigUpdateParams
from .azure_openai_embedding_config import AzureOpenAIEmbeddingConfig as AzureOpenAIEmbeddingConfig
from .cohere_embedding_config_param import CohereEmbeddingConfigParam as CohereEmbeddingConfigParam
from .configuration_retrieve_params import ConfigurationRetrieveParams as ConfigurationRetrieveParams
from .extract_get_completion_params import ExtractGetCompletionParams as ExtractGetCompletionParams
from .extract_v2_job_query_response import ExtractV2JobQueryResponse as ExtractV2JobQueryResponse
from .gemini_embedding_config_param import GeminiEmbeddingConfigParam as GeminiEmbeddingConfigParam
from .openai_embedding_config_param import OpenAIEmbeddingConfigParam as OpenAIEmbeddingConfigParam
from .parsing_get_completion_params import ParsingGetCompletionParams as ParsingGetCompletionParams
from .preset_retrieval_params_param import PresetRetrievalParamsParam as PresetRetrievalParamsParam
from .split_get_completion_response import SplitGetCompletionResponse as SplitGetCompletionResponse
from .advanced_mode_transform_config import AdvancedModeTransformConfig as AdvancedModeTransformConfig
from .bedrock_embedding_config_param import BedrockEmbeddingConfigParam as BedrockEmbeddingConfigParam
from .classify_get_completion_params import ClassifyGetCompletionParams as ClassifyGetCompletionParams
from .extract_generate_schema_params import ExtractGenerateSchemaParams as ExtractGenerateSchemaParams
from .extract_validate_schema_params import ExtractValidateSchemaParams as ExtractValidateSchemaParams
from .parsing_list_versions_response import ParsingListVersionsResponse as ParsingListVersionsResponse
from .pipeline_list_paginated_params import PipelineListPaginatedParams as PipelineListPaginatedParams
from .pipeline_metadata_config_param import PipelineMetadataConfigParam as PipelineMetadataConfigParam
from .webhook_config_retrieve_params import WebhookConfigRetrieveParams as WebhookConfigRetrieveParams
from .data_sink_list_paginated_params import DataSinkListPaginatedParams as DataSinkListPaginatedParams
from .page_screenshot_node_with_score import PageScreenshotNodeWithScore as PageScreenshotNodeWithScore
from .parsing_get_completion_response import ParsingGetCompletionResponse as ParsingGetCompletionResponse
from .retriever_list_paginated_params import RetrieverListPaginatedParams as RetrieverListPaginatedParams
from .classify_get_completion_response import ClassifyGetCompletionResponse as ClassifyGetCompletionResponse
from .pipeline_list_paginated_response import PipelineListPaginatedResponse as PipelineListPaginatedResponse
from .vertex_ai_embedding_config_param import VertexAIEmbeddingConfigParam as VertexAIEmbeddingConfigParam
from .managed_ingestion_status_response import ManagedIngestionStatusResponse as ManagedIngestionStatusResponse
from .azure_openai_embedding_config_param import AzureOpenAIEmbeddingConfigParam as AzureOpenAIEmbeddingConfigParam
from .data_source_reader_version_metadata import DataSourceReaderVersionMetadata as DataSourceReaderVersionMetadata
from .extract_v2_schema_validate_response import ExtractV2SchemaValidateResponse as ExtractV2SchemaValidateResponse
from .advanced_mode_transform_config_param import AdvancedModeTransformConfigParam as AdvancedModeTransformConfigParam
from .hugging_face_inference_api_embedding import HuggingFaceInferenceAPIEmbedding as HuggingFaceInferenceAPIEmbedding
from .webhook_config_list_paginated_params import WebhookConfigListPaginatedParams as WebhookConfigListPaginatedParams
from .llama_parse_supported_file_extensions import (
    LlamaParseSupportedFileExtensions as LlamaParseSupportedFileExtensions,
)
from .hugging_face_inference_api_embedding_param import (
    HuggingFaceInferenceAPIEmbeddingParam as HuggingFaceInferenceAPIEmbeddingParam,
)
from .hugging_face_inference_api_embedding_config import (
    HuggingFaceInferenceAPIEmbeddingConfig as HuggingFaceInferenceAPIEmbeddingConfig,
)
from .hugging_face_inference_api_embedding_config_param import (
    HuggingFaceInferenceAPIEmbeddingConfigParam as HuggingFaceInferenceAPIEmbeddingConfigParam,
)

# Rebuild cyclical models only after all modules are imported.
# This ensures that, when building the deferred (due to cyclical references) model schema,
# Pydantic can resolve the necessary references.
# See: https://github.com/pydantic/pydantic/issues/11250 for more context.
if _compat.PYDANTIC_V1:
    footer_item.FooterItem.update_forward_refs()  # type: ignore
    form.Form.update_forward_refs()  # type: ignore
    form_field.FormField.update_forward_refs()  # type: ignore
    form_list_item.FormListItem.update_forward_refs()  # type: ignore
    form_section.FormSection.update_forward_refs()  # type: ignore
    form_table.FormTable.update_forward_refs()  # type: ignore
    form_table_cell_items.FormTableCellItems.update_forward_refs()  # type: ignore
    header_item.HeaderItem.update_forward_refs()  # type: ignore
    list_item.ListItem.update_forward_refs()  # type: ignore
    parsing_get_response.ParsingGetResponse.update_forward_refs()  # type: ignore
    parsing_get_completion_response.ParsingGetCompletionResponse.update_forward_refs()  # type: ignore
    metadata_filters.MetadataFilters.update_forward_refs()  # type: ignore
    pipeline.Pipeline.update_forward_refs()  # type: ignore
    pipeline_list_item.PipelineListItem.update_forward_refs()  # type: ignore
    preset_retrieval_params.PresetRetrievalParams.update_forward_refs()  # type: ignore
    pipeline_retrieve_response.PipelineRetrieveResponse.update_forward_refs()  # type: ignore
    retriever.Retriever.update_forward_refs()  # type: ignore
    retriever_pipeline.RetrieverPipeline.update_forward_refs()  # type: ignore
else:
    footer_item.FooterItem.model_rebuild(_parent_namespace_depth=0)
    form.Form.model_rebuild(_parent_namespace_depth=0)
    form_field.FormField.model_rebuild(_parent_namespace_depth=0)
    form_list_item.FormListItem.model_rebuild(_parent_namespace_depth=0)
    form_section.FormSection.model_rebuild(_parent_namespace_depth=0)
    form_table.FormTable.model_rebuild(_parent_namespace_depth=0)
    form_table_cell_items.FormTableCellItems.model_rebuild(_parent_namespace_depth=0)
    header_item.HeaderItem.model_rebuild(_parent_namespace_depth=0)
    list_item.ListItem.model_rebuild(_parent_namespace_depth=0)
    parsing_get_response.ParsingGetResponse.model_rebuild(_parent_namespace_depth=0)
    parsing_get_completion_response.ParsingGetCompletionResponse.model_rebuild(_parent_namespace_depth=0)
    metadata_filters.MetadataFilters.model_rebuild(_parent_namespace_depth=0)
    pipeline.Pipeline.model_rebuild(_parent_namespace_depth=0)
    pipeline_list_item.PipelineListItem.model_rebuild(_parent_namespace_depth=0)
    preset_retrieval_params.PresetRetrievalParams.model_rebuild(_parent_namespace_depth=0)
    pipeline_retrieve_response.PipelineRetrieveResponse.model_rebuild(_parent_namespace_depth=0)
    retriever.Retriever.model_rebuild(_parent_namespace_depth=0)
    retriever_pipeline.RetrieverPipeline.model_rebuild(_parent_namespace_depth=0)
from .parsing_upload_file_params import ParsingUploadFileParams as ParsingUploadFileParams
